# Brush-Converter - 笔刷提取

**中文** | [English](README.en.md)

自存，用来提取和转换不同绘画软件的笔刷！

2025年11月23日，彻底解明 `.abr` 文件，可以完全解包 abr 文件的参数表，只需要微调（可以交给 AI 解决）就能反向打包。只要搞清参数对应关系，其他绘画软件的笔刷转换为 PS 笔刷使用彻底成为可能。

开源并遵循 [CC BY-NC 4.0](LICENSE) 协议，可以使用，但需要注明出处并且严禁商用！

<img width="1595" height="831" alt="image" src="https://github.com/user-attachments/assets/19aa9342-6ccc-46b1-9d42-629c675ca68e" />

## 这个项目做什么

这些脚本可以解包不同绘画软件笔刷中的材质图片和参数，包括 `.abr`（Photoshop）、`.brushset`（Procreate）、`.sut`（Clip Studio Paint）。目前**只能解包，还不能重新打包**。

- **`.brushset`（Procreate）** — [scripts/brushset-parser.py](scripts/brushset-parser.py) 解析了 brushset 的材质文件和笔刷参数。网上的土办法提取材质一般是直接用 zip 打开找材质文件，但很多笔刷采用 Procreate 内置材质，笔刷压缩包里是看不到的，这个项目补上了这部分。它也把 brushset 的参数解析为字典，理论上如果需要可以打包回去。但 Procreate 本身笔刷资源已经很丰富，所以打包回去意义不大。
- **`.abr`（Photoshop）** — [scripts/abr_solver.py](scripts/abr_solver.py) 参考[这份文档](http://fileformats.archiveteam.org/wiki/Photoshop_brush)成功提取了材质和参数。不清楚新版 abr 的文件规范，PS 的竞品个个都能解析 PS 的笔刷，做公益的反而找不到需要的资料，很费解。
- **`.sut`（Clip Studio Paint）** — [scripts/sut-parser.py](scripts/sut-parser.py) 用 sqlite3 解析，把最大的那个字段提取出来后以二进制形式写入文件，可以用 tar 解压。但这种方法只能提取出材质的副本（CSP 用材质的副本作为缩略图）和参数表，CSP 真正调用的材质文件已经被打包为 `.layer` 的数字资产了，目前还没查到要怎么读写。

打包回去暂时做不到，因为还不完全清楚新版 `.abr` 的规则，也解不开 `.sut` 笔刷里 `.layer` 文件的数字资产。

## 用法

需要 Python 3，安装依赖：

```bash
pip install -r requirements.txt
```

然后在终端中，进入 `scripts/` 文件夹（或自行调整路径）：

```bash
python brushset-parser.py path/to/file.brushset
python abr_solver.py path/to/file.abr
python sut-parser.py path/to/file.sut
```

提取出的图片和解析后的 JSON 参数会保存到运行目录下的 `cache/` 或 `<input>-output/` 文件夹中。

## 目录结构

```
scripts/          三个 Python 提取脚本：brushset-parser.py、abr_solver.py、sut-parser.py
docs/             参考资料（Photoshop .abr 格式文档）
samples/          用于测试解析器的示例文件
Images/           示例笔刷材质/缩略图素材
requirements.txt  Python 依赖列表
```

## 安全性

解压 `.brushset` 的 zip 条目和 `.sut` 内嵌 tar 数据时，都会经过 [scripts/safe_extract.py](scripts/safe_extract.py) 处理，它会拒绝任何路径会跳出目标输出目录的压缩包条目（防止 zip-slip / tar-slip 路径穿越攻击）。不安全的条目会被跳过并打印警告，不会写入磁盘。
