import subprocess
import os

# 定义源 Markdown 文件和目标 Word 文件的路径
markdown_file_path = 'input.md'
output_word_file_path = 'output.docx'

# 确保 Markdown 文件存在
if not os.path.exists(markdown_file_path):
    raise FileNotFoundError(f"未找到文件：{markdown_file_path}")

# 使用 pandoc 将 Markdown 文件转换为 Word 文件
pandoc_command = [
    "pandoc",                  # pandoc 结点命令
    markdown_file_path,        # 输入文件
    "-o", output_word_file_path,  # 输出文件，指定输出格式为 .docx
]

# 调用 subprocess 运行 pandoc 命令
try:
    subprocess.run(pandoc_command, check=True)
    print(f"转换成功，文件保存为：{output_word_file_path}")
except subprocess.CalledProcessError as e:
    raise Exception(f"pandoc 命令执行失败: {e}")