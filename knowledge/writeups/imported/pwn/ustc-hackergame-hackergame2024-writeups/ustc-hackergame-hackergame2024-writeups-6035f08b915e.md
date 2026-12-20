# 个人题解 第三部分

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B21CA2B6E308B3C`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/yezhiyi9670/part-3/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

小 A 有一台被重重限制的计算机，不仅没有联网，而且你只能通过 VNC 使用键鼠输入，看视频输出。上面有个秘密文件位于 /secret，你能帮他把文件丝毫不差地带出来吗？

## Concept

小 A 有一台被重重限制的计算机，不仅没有联网，而且你只能通过 VNC 使用键鼠输入，看视频输出。上面有个秘密文件位于 /secret，你能帮他把文件丝毫不差地带出来吗？

## Objective

Reproduce the documented solution for 个人题解 第三部分 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 提取帧
- 识别图片
- 识别图片 (command 2)
- 识别图片 (command 3)

## Tools

netcat, python, file, git, docker, dig

## Phases

### analysis: 提取帧

通过搜索不难知道，可以直接用 ffmpeg 提取视频内的场景（在我们这个情况下就是非重复帧）。 需要特别注意，上面的帧提取方法不会输出第一帧。我们将第一帧通过视频播放器手动截取出来，命名为 1-0000.png。还要注意，千万不能用 jpg 格式，不然前面的无损录制功亏一篑。 这样就提取好了。由于进行了严谨的准备工作，我们获得了非常漂亮的图片。 可以看到，这里所有相同的字符都长得一样（从像素级别上来讲），就算使用传统图像识别方法，可靠性也非常高了。

Documented artifact:
ffmpeg -i secret-video-1.mkv -vsync vfr -filter_complex "select=gt(scene\,0.01)" "frames/1-%04d.png"

### analysis: 识别图片

接下来我们可以用 OCR 来识别图片。但是，经测试，即使将黑色的终端部分截取出来，常用的 OCR 库还是不能准确把握文字的位置关系，甚至会偶尔出现错字。这肯定是不能接受的。鉴于我们获得的图片非常完美，可以考虑用传统的图像处理方法手搓一个 OCR。 这个 OCR 任务的关键是字符的位置关系。但是，终端使用是等宽字体，所以这是非常容易处理的。首先，我们要将每一帧中的终端区域截取出来。由于是同一个视频，只需要人工给定一组截取坐标即可。 接下来可以将有白色像素的坐标投影到两坐标轴上，并识别出区间。这些区间组成的网格可以准确确定每个字符的边界框，方便直接截取字符进行识别。 注意到第一张图片的第六列直接包含了 0~f 十六种字符。我们将这些字符截取出来作为样本。 另外添加一个全黑的样本。 之后，对于截取出的字符，我们可以直接通过模板匹配（Template Matching）进行识别。模板匹配算法需要四层循环，用 Python 写会很慢，识别一整个帧需要将近一分钟。提高 Python 速度的最好方法是完全避免使用 Python，因此我们直接用 OpenCV 的模板匹配功能。 在完成图片识别的全部逻辑

```plain
def crop_terminal_part(img: Image.Image, video_id: int):
    if(video_id == 1):
        return img.crop((73, 76, 543, 510))
    else:
        raise ValueError(f"Unknown video_id {video_id}")
```

### analysis: 识别图片 (command 2)

接下来我们可以用 OCR 来识别图片。但是，经测试，即使将黑色的终端部分截取出来，常用的 OCR 库还是不能准确把握文字的位置关系，甚至会偶尔出现错字。这肯定是不能接受的。鉴于我们获得的图片非常完美，可以考虑用传统的图像处理方法手搓一个 OCR。 这个 OCR 任务的关键是字符的位置关系。但是，终端使用是等宽字体，所以这是非常容易处理的。首先，我们要将每一帧中的终端区域截取出来。由于是同一个视频，只需要人工给定一组截取坐标即可。 接下来可以将有白色像素的坐标投影到两坐标轴上，并识别出区间。这些区间组成的网格可以准确确定每个字符的边界框，方便直接截取字符进行识别。 注意到第一张图片的第六列直接包含了 0~f 十六种字符。我们将这些字符截取出来作为样本。 另外添加一个全黑的样本。 之后，对于截取出的字符，我们可以直接通过模板匹配（Template Matching）进行识别。模板匹配算法需要四层循环，用 Python 写会很慢，识别一整个帧需要将近一分钟。提高 Python 速度的最好方法是完全避免使用 Python，因此我们直接用 OpenCV 的模板匹配功能。 在完成图片识别的全部逻辑

```python
# Save sample masks
for cy in range(0, 16):
    cx = 5
    filename = hex(cy)[2:]
    mask = img.crop((col_range[cx][0], row_range[cy][0], col_range[cx][1], row_range[cy][1]))
    mask.save(f"sample-masks/{filename}.0.png")
```

### analysis: 识别图片 (command 3)

接下来我们可以用 OCR 来识别图片。但是，经测试，即使将黑色的终端部分截取出来，常用的 OCR 库还是不能准确把握文字的位置关系，甚至会偶尔出现错字。这肯定是不能接受的。鉴于我们获得的图片非常完美，可以考虑用传统的图像处理方法手搓一个 OCR。 这个 OCR 任务的关键是字符的位置关系。但是，终端使用是等宽字体，所以这是非常容易处理的。首先，我们要将每一帧中的终端区域截取出来。由于是同一个视频，只需要人工给定一组截取坐标即可。 接下来可以将有白色像素的坐标投影到两坐标轴上，并识别出区间。这些区间组成的网格可以准确确定每个字符的边界框，方便直接截取字符进行识别。 注意到第一张图片的第六列直接包含了 0~f 十六种字符。我们将这些字符截取出来作为样本。 另外添加一个全黑的样本。 之后，对于截取出的字符，我们可以直接通过模板匹配（Template Matching）进行识别。模板匹配算法需要四层循环，用 Python 写会很慢，识别一整个帧需要将近一分钟。提高 Python 速度的最好方法是完全避免使用 Python，因此我们直接用 OpenCV 的模板匹配功能。 在完成图片识别的全部逻辑

```python
def detect_one_char(cropped_cv2_img):
    best_score, second_best_score = 9e9, 9e9
    best_match = None
    for mask_meta in sample_masks:
        char = mask_meta[0]
        if char == 'void': char = ' '
        current_score = 9e9
        for mask in mask_meta[1:]:
            result = cv2.matchTemplate(cropped_cv2_img, mask, cv2.TM_SQDIFF_NORMED)
            (minVal, maxVal, minLoc, maxLoc) = cv2.minMaxLoc(result)
            current_score = min(current_score, minVal)
        if current_score <= best_score:
            second_best_score = best_score
            best_score = current_score
            best_match = char
        elif current_score <= second_best_score:
            second_best_score = current_score
    confidence_ratio = 9e9
    if best_score != 0:
        confidence_ratio = second_best_score / best_score
    if confidence_ratio < 1.5:
        return (best_match, confidence_ratio)
    return best_match
```

### analysis: 丢帧检测 & 文本文件整合

接下来就是整合文本文件。具体做法是以地址列为键，以后面的十六进制串为值，将所有的文本数据存进去，然后从头到尾扫一遍检查缺少哪些内容。 确实丢了些帧，但是不多。我们回到 VNC，找到这些部分，然后手动截图（注意显示缩放比仍然需要调到 100%），存为 2-%04d.png，然后更新一下图片裁剪逻辑（因为手动截图保证只包含终端黑色区域，不需要再次裁剪）。 把这些图也识别出来，然后重新整合。 这次对了，我们的文件输出到了 dist/secret.hexdump。

```python
max_addr = 0
addr_content_map = {}
for name in os.listdir('output'):
    filename = f"output/{name}"
    lines = open(filename, 'r', encoding='utf-8').read().split("\n")
    for line in lines:
        if line.strip() == '': continue
        addr_spec = line.split(' ')[0]
        addr = int(addr_spec, 16)
        addr_content_map[addr] = line[len(addr_spec) + 1:]
        max_addr = max(max_addr, addr)

os.makedirs('dist/', exist_ok=True)
dump_fp = open('dist/secret.hexdump', 'w', encoding='utf-8')

seg_start = None
for addr in range(0, max_addr + 32, 16):
    rest_spec = ''
    if addr <= max_addr:
        rest_spec = addr_content_map.get(addr)
        dump_fp.write(f'{hex(addr)[2:].zfill(7)} {rest_spec}\n')
    if None == rest_spec and seg_start == None:
        seg_start = addr
    if None != rest_spec and seg_start != None:
        print(f'Missing segment ({hex(seg_start)}, {hex(addr)})')
        seg_start = None

dump_fp.close()
print(f'max_addr: {hex(max_addr)}')
```

### analysis: 丢帧检测 & 文本文件整合 (command 2)

接下来就是整合文本文件。具体做法是以地址列为键，以后面的十六进制串为值，将所有的文本数据存进去，然后从头到尾扫一遍检查缺少哪些内容。 确实丢了些帧，但是不多。我们回到 VNC，找到这些部分，然后手动截图（注意显示缩放比仍然需要调到 100%），存为 2-%04d.png，然后更新一下图片裁剪逻辑（因为手动截图保证只包含终端黑色区域，不需要再次裁剪）。 把这些图也识别出来，然后重新整合。 这次对了，我们的文件输出到了 dist/secret.hexdump。

Documented artifact:
Missing segment (0x151d0, 0x154b0)
Missing segment (0x15620, 0x15900)
Missing segment (0x20e20, 0x20f90)
Missing segment (0x2e8a0, 0x2ea10)
Missing segment (0x32ac0, 0x32c30)
Missing segment (0x4fb10, 0x4fc80)
Missing segment (0x4ff60, 0x500d0)
Missing segment (0x527a0, 0x52910)
Missing segment (0x65f90, 0x66100)
Missing segment (0x6c150, 0x6c2c0)
Missing segment (0x6f960, 0x6fad0)
Missing segment (0x73000, 0x73170)
Missing segment (0x76980, 0x76af0)
max_addr: 0x7fff0

### analysis: 丢帧检测 & 文本文件整合 (command 3)

接下来就是整合文本文件。具体做法是以地址列为键，以后面的十六进制串为值，将所有的文本数据存进去，然后从头到尾扫一遍检查缺少哪些内容。 确实丢了些帧，但是不多。我们回到 VNC，找到这些部分，然后手动截图（注意显示缩放比仍然需要调到 100%），存为 2-%04d.png，然后更新一下图片裁剪逻辑（因为手动截图保证只包含终端黑色区域，不需要再次裁剪）。 把这些图也识别出来，然后重新整合。 这次对了，我们的文件输出到了 dist/secret.hexdump。

```python
def crop_terminal_part(img: Image.Image, video_id: int):
    if(video_id == 1):
        return img.crop((73, 76, 543, 510))
    elif(video_id == 2):
        return img
    else:
        raise ValueError(f"Unknown video_id {video_id}")
```

### analysis: 还原二进制文件

最后就是通过 hexdump 还原二进制文件。上网搜索得知可以使用 xxd 命令。 _（Windows 为什么有 xxd 呢？因为安装了 busybox。当然，你也可以用 Git Bash 里面的那个）_ 看起来是对了，可为什么 hash 对不上呢？我们再 hexdump 一下我们获得的文件。 字节序反了！那只能自己写逻辑来重建文件了。 _（注：事实上把这个反了的 hexdump 文件再 xxd 一次就倒回来了，但是当时没想到）_ 你过关！

Documented artifact:
xxd -r secret.hexdump > secret

### analysis: 还原二进制文件 (command 2)

最后就是通过 hexdump 还原二进制文件。上网搜索得知可以使用 xxd 命令。 _（Windows 为什么有 xxd 呢？因为安装了 busybox。当然，你也可以用 Git Bash 里面的那个）_ 看起来是对了，可为什么 hash 对不上呢？我们再 hexdump 一下我们获得的文件。 字节序反了！那只能自己写逻辑来重建文件了。 _（注：事实上把这个反了的 hexdump 文件再 xxd 一次就倒回来了，但是当时没想到）_ 你过关！

```python
dump_fp = open('dist/secret.hexdump', 'r', encoding='utf-8')
secret_fp = open('dist/secret', 'wb')

for line in dump_fp.read().split("\n"):
    if line.strip() == '': continue
    for hex_int16 in line.split(" ")[1:]:
        bytes_int16 = bytes.fromhex(hex_int16[2:4] + hex_int16[0:2])
        secret_fp.write(bytes_int16)

secret_fp.close()
dump_fp.close()
```

### analysis: 16. Docker for Everyone Plus\*

X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 Docker，之前他直接将同学的用户加入 docker 组，但在去年参加了信息安全大赛之后，他发现将用户加入 docker 用户组相当于给了 root 权限。于是他想到了一个好方法，只授予普通用户使用 sudo 运行特定 Docker 命令的权限，这样就不需要给同学完整的 sudo 权限，也不用将同学加入 docker 组了！ 但果真如此吗？ 提供的环境会自动登录低权限的 user 用户。登录后可以通过特定的 sudo docker 命令使用 Docker，通过 sudo -l 可以查看允许提权执行的命令。读取 /flag（注意其为软链接）获取 flag。 提供的环境中有 rz 命令，可以使用 ZMODEM 接收文件。 注：两问中的 sudo -l 限制分别如下，

Documented artifact:
(root) NOPASSWD: /usr/bin/docker run --rm -u 1000\:1000 *, /usr/bin/docker
    image load, !/usr/bin/docker * -u0*, !/usr/bin/docker * -u?0*,
    !/usr/bin/docker * --user?0*, !/usr/bin/docker * -ur*, !/usr/bin/docker
    * -u?r*, !/usr/bin/docker * --user?r*

### analysis: 16. Docker for Everyone Plus\* (command 2)

X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 Docker，之前他直接将同学的用户加入 docker 组，但在去年参加了信息安全大赛之后，他发现将用户加入 docker 用户组相当于给了 root 权限。于是他想到了一个好方法，只授予普通用户使用 sudo 运行特定 Docker 命令的权限，这样就不需要给同学完整的 sudo 权限，也不用将同学加入 docker 组了！ 但果真如此吗？ 提供的环境会自动登录低权限的 user 用户。登录后可以通过特定的 sudo docker 命令使用 Docker，通过 sudo -l 可以查看允许提权执行的命令。读取 /flag（注意其为软链接）获取 flag。 提供的环境中有 rz 命令，可以使用 ZMODEM 接收文件。 注：两问中的 sudo -l 限制分别如下，

Documented artifact:
(root) NOPASSWD: /usr/bin/docker run --rm --security-opt\=no-new-privileges
    -u 1000\:1000 *, /usr/bin/docker image load, !/usr/bin/docker * -u0*,
    !/usr/bin/docker * -u?0*, !/usr/bin/docker * --user?0*,
    !/usr/bin/docker * -ur*, !/usr/bin/docker * -u?r*, !/usr/bin/docker *
    --user?r*, !/usr/bin/docker * --privileged*, !/usr/bin/docker *
    --device*

### analysis: 先跑一个容器起来再说

我们需要上传一个足够轻量的基础镜像，而 alpine 镜像打包成 tar 只有 9MB，非常合适。经过测试，环境内有 gzip，因此我们还可以上传 tar.gz 文件，这样就只有 3MB 了。 根据 sudo -l 限制，docker image load 不能带任何参数，而 docker run 需要这样开头： docker run --rm -u 1000:1000。这强制要求我们使用低权限的 uid 1000 运行容器。 上传文件 alpine.tar.gz 到 /tmp 后，执行这些就可以导入镜像并运行。书接上回，上次我们在 Docker 题目中将主机的根目录直接挂载到了容器里，所以这次也这么做。 于是容器就顺利跑起来了。我们探索一下：

Documented artifact:
gzip -d alpine.tar.gz
sudo docker image load < alpine.tar
sudo docker run --rm -u 1000:1000 -v /:/host -it alpine

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/yezhiyi9670/part-3/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
