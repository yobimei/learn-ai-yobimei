import csv
import json
import os
import re
import time
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

# ========== 知乎话题链接 ==========
TOPIC_URL = "https://www.zhihu.com/topic/19731715/hot"

# 作业要求
QUESTION_LIMIT = 20
ANSWER_LIMIT = 10

# 文件路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_CSV = os.path.join(BASE_DIR, "zhihu_topic.csv")
COOKIE_FILE = os.path.join(BASE_DIR, "zhihu_cookies.json")


def clean_text(text):
    """去掉多余空白，保留纯文字。"""
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    text = text.replace("\u200b", "").replace("\xa0", " ")
    return text.strip()


def load_cookies():
    with open(COOKIE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def get_question_links(page):
    """在话题页滚动，收集前 20 个问题链接。"""
    seen = set()
    links = []

    for scroll_count in range(60):
        page.wait_for_timeout(1500)

        elements = page.query_selector_all("a[href*='/question/']")

        for element in elements:
            try:
                href = element.get_attribute("href")
                if not href:
                    continue

                path = urlparse(href).path
                match = re.match(r"^/question/(\d+)", path)
                if not match:
                    continue

                question_id = match.group(1)
                if question_id in seen:
                    continue

                title = clean_text(element.inner_text())
                if len(title) < 3:
                    continue

                url = f"https://www.zhihu.com/question/{question_id}"
                seen.add(question_id)
                links.append((url, title))

                print(
                    f"已发现问题 {len(links)}/{QUESTION_LIMIT}："
                    f"{title[:50]}"
                )

                if len(links) >= QUESTION_LIMIT:
                    return links[:QUESTION_LIMIT]

            except Exception:
                continue

        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(2500)

    return links[:QUESTION_LIMIT]


def get_question_detail(page, url):
    """获取问题标题和问题具体内容。"""
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3500)

    title = ""
    description = ""

    title_element = page.query_selector("h1")
    if title_element:
        title = clean_text(title_element.inner_text())

    description_selectors = [
        ".QuestionRichText",
        ".QuestionHeader-detail",
        "[class*='QuestionRichText']",
        "[class*='QuestionHeader-detail']",
        ".rich-text.ztext",
    ]

    for selector in description_selectors:
        elements = page.query_selector_all(selector)
        texts = []

        for element in elements:
            text = clean_text(element.inner_text())
            if text:
                texts.append(text)

        if texts:
            description = max(texts, key=len)
            break

    if not title:
        title = page.title()

    return title, description


def get_answers(page):
    """滚动问题详情页，收集前 10 条回答。"""
    answers = []
    seen_answer_text = set()

    for scroll_count in range(40):
        page.wait_for_timeout(1500)

        answer_cards = page.query_selector_all(
            "[class*='AnswerItem'], .List-item"
        )

        for card in answer_cards:
            try:
                content_element = card.query_selector(
                    "[class*='RichText'], .RichText, .ztext"
                )

                if content_element:
                    content = clean_text(content_element.inner_text())
                else:
                    content = clean_text(card.inner_text())

                if len(content) < 10:
                    continue

                if content in seen_answer_text:
                    continue

                seen_answer_text.add(content)
                answers.append(content)

                print(
                    f"  已获取回答 {len(answers)}/{ANSWER_LIMIT}"
                )

                if len(answers) >= ANSWER_LIMIT:
                    return answers[:ANSWER_LIMIT]

            except Exception:
                continue

        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(2000)

    return answers[:ANSWER_LIMIT]


def main():
    if not os.path.exists(COOKIE_FILE):
        print("未找到 zhihu_cookies.json，请先运行登录保存 Cookie 的代码。")
        return

    cookies = load_cookies()
    rows = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="msedge",
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled"
            ]
        )

        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
            )
        )

        context.add_cookies(cookies)
        page = context.new_page()

        print("打开知乎话题页……")
        page.goto(
            TOPIC_URL,
            wait_until="domcontentloaded",
            timeout=60000
        )
        page.wait_for_timeout(5000)

        question_links = get_question_links(page)
        print(f"共收集到 {len(question_links)} 个问题。")

        if not question_links:
            print("没有收集到问题，请把终端输出和页面截图发给我。")
            browser.close()
            return

        for index, (question_url, fallback_title) in enumerate(
            question_links,
            start=1
        ):
            print(
                f"\n正在处理第 {index} 个问题：{question_url}"
            )

            try:
                title, description = get_question_detail(
                    page,
                    question_url
                )

                if not title:
                    title = fallback_title

                answers = get_answers(page)

                if answers:
                    for answer_index, answer in enumerate(
                        answers,
                        start=1
                    ):
                        rows.append(
                            {
                                "问题名": title,
                                "问题具体内容": description,
                                "回答信息": answer,
                            }
                        )
                        print(
                            f"  已保存第 {answer_index} 条回答"
                        )
                else:
                    rows.append(
                        {
                            "问题名": title,
                            "问题具体内容": description,
                            "回答信息": "",
                        }
                    )
                    print("  没有获取到回答，已保留问题信息。")

            except Exception as e:
                print(f"处理失败：{e}")
                rows.append(
                    {
                        "问题名": fallback_title,
                        "问题具体内容": "",
                        "回答信息": f"获取失败：{e}",
                    }
                )

            # 每个问题之间暂停，降低风控风险
            time.sleep(2)

        browser.close()

    fieldnames = [
        "问题名",
        "问题具体内容",
        "回答信息"
    ]

    with open(
        OUTPUT_CSV,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\n完成！共写入 {len(rows)} 行数据。")
    print(f"CSV 文件位置：{OUTPUT_CSV}")


if __name__ == "__main__":
    main()
