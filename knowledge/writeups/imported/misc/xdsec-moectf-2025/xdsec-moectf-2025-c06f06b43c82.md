# 万里挑一

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AA453084DA59650`
> Repository: XDSEC/MoeCTF_2025
> Original path: writeups/lo4pca/Misc/万里挑一.md
> Source: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Misc/万里挑一.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MoeCTF 2025
**Difficulty:** 

## Description

Public moectf 2025 write-up for 万里挑一.

## Concept

Reproduce the documented solution for 万里挑一 and recover the flag.

## Objective

Reproduce the documented solution for 万里挑一 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
#谢谢你deepseek
import zipfile
import os
import shutil
import tempfile
import pyzipper
def extract_zip(zip_path, extract_to, password=<REDACTED_SECRET>
    """解压zip文件，支持AES加密"""
    try:
        if password:
            with pyzipper.AESZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_to, pwd=<REDACTED_SECRET>
                return True
        else:
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_to)
                return True
    except:
        return False

def find_txt_files(directory):
    """在目录中查找txt文件"""
    txt_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.txt'):
                txt_files.append(os.path.join(root, file))
    return txt_files

def read_password_from_txt(txt_file):
    """从txt文件中读取密码"""
    try:
        with open(txt_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if content.startswith('The password is:'):
                return content.split(':')[1].strip()
    except (UnicodeDecodeError, IndexError, FileNotFoundError):
        pass
    return None

def test_lock_zip_password(password):
    """测试密码是否能解压lock.zip"""
    temp_dir = tempfile.mkdtemp()
    try:
        success = extract_zip('lock.zip', temp_dir, password)
        return success
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

def process_zip_file(zip_path, depth=0, max_depth=100):
    """递归处理zip文件"""
    if depth > max_depth:
        return None
    
    temp_dir = tempfile.mkdtemp()
    try:
        # 解压当前zip文件
        if not extract_zip(zip_path, temp_dir):
            return None
        
        # 检查是否有txt文件
        txt_files = find_txt_files(temp_dir)
        for txt_file in txt_files:
            password = <REDACTED_SECRET>
            if password:
                <REDACTED_SECRET>"找到潜在密码: {password}")
                if test_lock_zip_password(password):
                    print(f"成功找到lock.zip的密码: {password}")
                    return password
        
        # 如果没有找到txt文件，查找下一层的zip文件
        zip_files = []
        for root, _, files in os.walk(temp_dir):
            for file in files:
                if file.endswith('.zip'):
                    zip_files.append(os.path.join(root, file))
        
        # 递归处理每个zip文件
        for next_zip in zip_files:
            result = process_zip_file(next_zip, depth + 1, max_depth)
            if result:
                return result
        
        return None
        
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

def main():
    # 检查文件是否存在
    if not os.path.exists('password.zip'):
        print("错误: 找不到password.zip文件")
        return
    
    if not os.path.exists('lock.zip'):
        print("错误: 找不到lock.zip文件")
        return
    
    print("开始搜索密码...")
    
    # 处理初始的password.zip
    password = <REDACTED_SECRET>'password.zip', max_depth=50)
    
    if password:
        <REDACTED_SECRET>"\n✅ 成功找到lock.zip的密码: {password}")
    else:
        print("\n❌ 未找到正确的密码")

if __name__ == "__main__":
    main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
bkcrack -C flag.zip -c "明文.exe" -p ./known -o 64
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
bkcrack -C flag.zip -k eec878a3 6808e48f 3aa41bd8 -D decrypted.zip
```

## Source

- Repository: `XDSEC/MoeCTF_2025`
- Path: `writeups/lo4pca/Misc/万里挑一.md`
- Commit: `da9e708029f4666da270064c5776ddd29c61dd6f`
- URL: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/writeups/lo4pca/Misc/万里挑一.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
