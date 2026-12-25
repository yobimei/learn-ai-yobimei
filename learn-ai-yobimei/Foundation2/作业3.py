from builtins import str
import csv
import html
import json
import time
import requests
from bs4 import BeautifulSoup

#列表项目接口地址
LIST_URL = "https://summer.ospp.ac.cn/api/getProList"
#项目详情接口地址
DETAIL_URL = "https://summer.ospp.ac.cn/api/getProDetail"

ask_page=20

CSV_FILE="ospp_projects.csv"

headers={
    # 告诉服务器是浏览器发起的请求
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",

    # 告诉服务器发送的是JSON 
    "Content-Type": "application/json",

    # 告诉服务器请求是哪个页面的
    "Referer": "https://summer.ospp.ac.cn/org/projectlist",

    # 告诉服务器请求来源域名
    "Origin": "https://summer.ospp.ac.cn"
}
session = requests.Session()
session.headers.update(headers)

def clean_text(value):
    if value is None:
        return""

    return html.unescape(str(value)).strip()

def html_text(value):
    if value is None:
        return""

    str_text=str(value)
    soup=BeautifulSoup(str_text,"html.parser")
    words=soup.get_text("\n")
    # 提取文字；不同标签之间用换行符隔开
    text = soup.get_text("\n")
    
    lines=[]
    for line in text.splitlines():#先把整段文字按换行拆开，再把每一行首尾的空格删掉
        lines.append(line.strip())
    

    # 只保留非空行，删除连续空行
    lines = [line for line in lines if line!=""]#if line=if line!=""

    # 最后用换行符重新连接成完整文本
    return "\n".join(lines).strip()

def parse_tags(value):
    #它负责把接口返回的技术标签、编程语言等数据，整理成适合写入 CSV 的普通字符串
    if value is None:
        return ""

    # 如果是字符串，尝试把它解析成 Python 的列表或字典
    if isinstance(value, str):#判断value是不是字符串类型。
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            # 如果不是合法 JSON，就按照普通文本处理
            return clean_text(value)

    # 如果解析后不是列表，也按照普通文本处理
    if not isinstance(value, list):
        return clean_text(value)

    # 用来保存整理后的标签
    result = []

    # 遍历列表中的每一个标签
    for item in value:
        if isinstance(item, list):
            # 如果是嵌套列表，例如 ["os", "Compiler"]，用 / 连接
            tag = "/".join(
                str(x).strip()
                for x in item
                if str(x).strip()
            )
        else:
            # 普通字符串标签直接清理
            tag = clean_text(item)

        # 只有非空标签才加入结果
        if tag:
            result.append(tag)

    # 多个标签之间用分号连接
    return ";".join(result)

def parse_output_requirements(value):
    """
    解析项目产出要求。

    接口中的格式可能是：
    [
        {
            "title": "第一部分",
            "children": ["要求1", "要求2"]
        }
    ]

    最终整理成：
    第一部分：要求1；要求2
    """

    # 空值直接返回
    if value is None:
        return ""

    # 如果是 JSON 字符串，先解析
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            return clean_text(value)

    # 如果不是列表，就按普通文本处理
    if not isinstance(value, list):
        return clean_text(value)

    # 保存每个部分
    parts = []

    # 遍历每一个“标题 + 子要求”对象
    for group in value:
        # 正常情况下 group 应该是字典
        if not isinstance(group, dict):
            continue

        # 读取标题
        title = clean_text(group.get("title"))

        # 读取具体要求
        children = group.get("children", [])

        # 如果 children 是列表，就把里面的要求用分号连接
        if isinstance(children, list):
            child_text = "；".join(
                clean_text(child)
                for child in children
                if clean_text(child)
            )
        else:
            # 如果不是列表，就直接转成文本
            child_text = clean_text(children)

        # 标题和内容都存在时，组成“标题：内容”
        if title and child_text:
            parts.append(f"{title}:{child_text}")

        # 只有标题时，只保留标题
        elif title:
            parts.append(title)

        # 只有内容时，只保留内容
        elif child_text:
            parts.append(child_text)

    # 不同部分之间用换行隔开
    return "\n".join(parts)

# ========== 3. 获取项目列表 ==========


def get_project_list():
    """
    请求项目列表。
    你现在只有一页，所以不再传入 page_num,固定请求第一页。
    """

    # 这是浏览器实际发送的请求参数
    payload = {
        "supportLanguage": [],
        "techTag": [],
        "programmingLanguageTag": [],
        "completionTime": [],
        "difficulty": [],
        "lang": "zh",
        "orgName": [],
        "pageNum": 1,
        "pageSize": ask_page,
        "programName": "",
        "programType": 1
    }

    # 向列表接口发送 POST 请求
    response = session.post(
        LIST_URL,

        # 把字典转换成 JSON 字符串
        data=json.dumps(payload, ensure_ascii=False),

        # 设置 30 秒超时，防止一直等待
        timeout=30
    )

    # 如果状态码不是 200，就抛出异常
    response.raise_for_status()

    # 把服务器返回的 JSON 转成 Python 字典
    return response.json()

# ========== 4. 获取项目详情 ==========

def get_project_detail(program_code):
    """
    根据项目编号获取详情。

    注意：
    详情接口要求的参数名是 programId,
    它的值来自列表中的 programCode。
    """

    # 构造详情请求参数
    payload = {
        "programId": program_code
    }

    # 发送 POST 请求
    response = session.post(
        DETAIL_URL,
        data=json.dumps(payload, ensure_ascii=False),
        timeout=30
    )

    # 检查 HTTP 状态码
    response.raise_for_status()

    # 返回解析后的 JSON 数据
    return response.json()

# ========== 5. 主程序 ==========

def main():
    """
    程序的主要执行流程：
    1. 获取列表
    2. 遍历每个项目
    3. 请求详情
    4. 清洗字段
    5. 写入 CSV
    """

    # 请求第一页项目列表
    list_data = get_project_list()

    # total 表示项目总数
    total = list_data.get("total", 0)

    # rows 是当前页的项目列表
    rows = list_data.get("rows", [])

    # 在终端打印基本信息，方便检查
    print(f"项目总数：{total}")
    print(f"本页获取到：{len(rows)} 条")

    # 定义 CSV 的表头，也就是每一列的名称
    fieldnames = [
        "项目编号",
        "项目名称",
        "英文名称",
        "机构名称",
        "项目难度",
        "技术领域标签",
        "编程语言标签",
        "支持语言",
        "项目方向",
        "开发周期",
        "项目简述",
        "项目产出要求",
        "技术要求",
        "项目备注",
        "仓库地址",
        "详情接口"
    ]

    # 打开 CSV 文件。
    # encoding="utf-8-sig" 可以让 Excel 打开中文时不乱码。
    # newline="" 是 Python 官方推荐的 CSV 写法，避免多出空行。
    with open(
        CSV_FILE,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as f:

        # 创建 CSV 写入对象
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        # 先写入表头
        writer.writeheader()

        # 遍历列表中的每一个项目。
        # enumerate 会同时给出序号和项目数据。
        for index, item in enumerate(rows, start=1):

            # 从列表数据中取出项目编号
            program_code = clean_text(item.get("programCode"))

            # 打印当前进度
            print(
                f"正在获取详情 {index}/{len(rows)}:{program_code}"
            )

            try:
                # 用项目编号请求详情
                detail_data = get_project_detail(program_code)

                # 有些接口会把真正的数据放在 data 字段中。
                # 如果存在 data，就使用 data；否则直接使用整个返回值。
                if isinstance(detail_data, dict) and "data" in detail_data:
                    detail = detail_data.get("data") or {}
                else:
                    detail = detail_data

                # 如果详情返回的不是字典，就使用列表数据作为兜底
                if not isinstance(detail, dict):
                    detail = item

            except Exception as e:
                # 如果某一个详情请求失败，打印错误，但不让整个程序停止
                print(
                    f"详情请求失败：{program_code}，错误：{e}"
                )

                # 失败时继续使用列表里已经有的数据
                detail = item

            # 构造一条要写入 CSV 的数据。
            # 每一个 get 都先从详情取，详情没有时再从列表取。
            row = {
                "项目编号": clean_text(
                    detail.get(
                        "programCode",
                        item.get("programCode")
                    )
                ),

                "项目名称": clean_text(
                    detail.get(
                        "programName",
                        item.get("programName")
                    )
                ),

                "英文名称": clean_text(
                    detail.get(
                        "programNameEN",
                        item.get("programNameEN")
                    )
                ),

                "机构名称": clean_text(
                    detail.get(
                        "orgName",
                        item.get("orgName")
                    )
                ),

                "项目难度": clean_text(
                    detail.get(
                        "difficulty",
                        item.get("difficulty")
                    )
                ),

                "技术领域标签": parse_tags(
                    detail.get(
                        "techTag",
                        item.get("techTag")
                    )
                ),

                "编程语言标签": parse_tags(
                    detail.get(
                        "programmingLanguageTag",
                        item.get("programmingLanguageTag")
                    )
                ),

                "支持语言": parse_tags(
                    detail.get(
                        "supportLanguage",
                        item.get("supportLanguage")
                    )
                ),

                "项目方向": clean_text(
                    detail.get(
                        "directionTitle",
                        item.get("directionTitle")
                    )
                ),

                "开发周期": clean_text(
                    detail.get(
                        "completionTime",
                        item.get("completionTime")
                    )
                ),

                "项目简述": html_text(
                    detail.get(
                        "programDesc",
                        item.get("programDesc")
                    )
                ),

                "项目产出要求": parse_output_requirements(
                    detail.get(
                        "outputRequirement",
                        item.get("outputRequirement")
                    )
                ),

                "技术要求": html_text(
                    detail.get(
                        "techRequirement",
                        item.get("techRequirement")
                    )
                ),

                "项目备注": html_text(
                    detail.get(
                        "programRemark",
                        item.get("programRemark")
                    )
                ),

                "仓库地址": parse_tags(
                    detail.get(
                        "repo",
                        item.get("repo")
                    )
                ),

                # 保存详情接口地址，方便检查
                "详情接口": DETAIL_URL
            }

            # 把当前项目写入 CSV
            writer.writerow(row)

            # 每次请求详情后暂停 0.3 秒，降低请求频率
            time.sleep(0.3)

    # 全部处理完成后打印提示
    print(f"全部完成！结果已保存到：{CSV_FILE}")

# Python 的程序入口。
# 当直接运行这个文件时，执行 main()。
# 如果这个文件被其他文件导入，则不会自动执行。
if __name__ == "__main__":
    main()