import requests
import re
from urllib.parse import urljoin#自动帮你补全链接
from bs4 import BeautifulSoup
import time


base_url="https://jwch.fzu.edu.cn/jxtz.htm"
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36 Edg/159.0.0.0"

}
all_notices = []
#清理文字
def clean_text(text):
    if not text:
        return""
    text=re.sub(r"\s+"," ",text)#正则替换
    return text.strip()#去掉文字开头和结尾的空格，换行

#获取网页HTML
def get_html(url):
    response=requests.get(url,headers=headers,timeout=15)#表示最多等待15秒
    response.encoding=response.apparent_encoding #设置网页编码，以防中文网页编码判断错误，显示乱码
    response.raise_for_status()#检查请求是否成功
    return response.text

#解析列表页
def parse_list(html, base_url):
    soup = BeautifulSoup(html, "html.parser")#把html文本交给BeatifulSoup解析
    notices = [] #创建一个空列表存放所有通知

    #soup.find_all(标签名, 筛选条件)
    #循环遍历
    for a in soup.find_all("a",href=True,title=True): #从网页里找出所有带有href属性的<a>链接标签，然后一个一个放进变量a
        title=clean_text(a.get_text())
        if not title:
            continue
        href=a["href"]
        if "info/" not in href:
            continue
        join_url=urljoin(base_url,href)

        #从链接父节点附近寻找日期和通知人
        parent_text=clean_text(a.parent.get_text())#取出链接里的文字
        date_match=re.search(r"\d{4}-\d{2}-\d{2}",parent_text)
        date=date_match.group() if date_match else ""

        dept_match=re.search(r"【(.*?)】",parent_text)
        people = dept_match.group(1) if dept_match else ""#如果找到了通知人，就取第一个括号里面的内容

        notices.append(
            {"通知人":people,
             "标题":title,
             "日期":date,
             "详情链接":join_url

            }
        )
    return notices
html=get_html(base_url)#调用函数get_html
notices=parse_list(html,base_url)

for notice in notices[:5]:#取列表的前5个元素
    print(notice)

def parse_detail(html,url):
    soup=BeautifulSoup(html,"html.parser")#使用解析器，解析结果保存到 `soup`

    #标题
    title=""
    h4=soup.find("h4")#寻找最大标题
    if h4:#找到h1，才执行里面的代码
        title=clean_text(h4.get_text())

    #发布时间

    pub_time=""
    papper_text=clean_text(soup.get_text())
    t_match=re.search(r"\d{4}-\d{2}-\d{2}",papper_text)
    if t_match:
        pub_time=t_match.group()

    #尝试在页面里找到正文所在的区域
    content_node=(
        soup.find("div",class_=re.compile(r"vlist|content|article|news", re.I))
        or soup.find("div",id=re.compile(r"vsb_content|content", re.I))
        or soup
    )
    content=clean_text(content_node.get_text("\n",strip=True))

    #附件
    attachments=[]
    for a in soup.find_all("a",href=True):
        href=a["href"]
        attachment_name=clean_text(a.get_text())
        if "download.jsp" in href or "attach" in href.lower():
            attachment_url = urljoin(url, href)

            parent_text=clean_text(a.parent.get_text())
            download_match=re.search(r"已下载\s*(\d+)\s*次",parent_text)
            download_count=download_match.group(1) if download_match else""
            attachments.append(
                f"{attachment_name}|{attachment_url}|下载次数：{download_count}"

            )
    attachment_info = ":".join(attachments)
    print("正文长度：", len(content))
    print("正文前100字：", content[:100])

    return {
        "标题": title,
        "发布时间": pub_time,
        "正文": content,
        "附件信息": attachment_info
    }
for page in range(1, 31):
    if page == 1:
        page_url = base_url
    else:
        page_url = f"https://jwch.fzu.edu.cn/jxtz/{218 - page}.htm"

    print(f"正在抓取第 {page} 页：{page_url}")

    html = get_html(page_url)
    notices = parse_list(html, page_url)

    print(f"本页解析到 {len(notices)} 条")
    all_notices.extend(notices)

    print(f"当前累计 {len(all_notices)} 条")

    if len(all_notices) >= 500:
        break

    time.sleep(1)#让程序暂停一秒
# 只处理前 500 条
for index, notice in enumerate(all_notices[:500], start=1):
    try:
        print(f"正在解析第 {index}/500 条详情页：{notice['详情链接']}")

        detail_html = get_html(notice["详情链接"])
        detail = parse_detail(detail_html, notice["详情链接"])

        notice["发布时间"] = detail["发布时间"]
        notice["正文"] = detail["正文"]
        notice["附件信息"] = detail["附件信息"]

        time.sleep(1)

    except Exception as e:
        print("详情页解析失败：", notice["详情链接"])
        print("错误原因：", e)

        notice["发布时间"] = ""
        notice["正文"] = ""
        notice["附件信息"] = ""



import csv

with open(
    "fzu_notices.csv",
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "通知人",
            "标题",
            "日期",
            "详情链接",
            "发布时间",
            "正文",
            "附件信息"
        ]
    )

    writer.writeheader()
    writer.writerows(all_notices[:500])

print("CSV 保存完成:fzu_notices.csv")
print("实际保存数量：", len(all_notices[:500]))
