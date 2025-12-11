# 音频文件重命名工具 (Audio File Renamer)

这个Python程序可以批量重命名音频文件，将文件名自动改为"标题+作者"的格式，支持多种音频格式，包含完整的错误处理和预览功能。

## 快速开始

### 方法1：使用批处理文件（推荐Windows用户）

1. **环境设置**

   ```cmd
   # 双击运行 setup.bat 或在命令行执行
   setup.bat
   ```
   
   这个脚本会自动：
   - 检查Python是否已安装
   - 创建虚拟环境（.venv目录）
   - 安装所需依赖包
   - 设置UTF-8编码支持

2. **运行程序**

   ```cmd
   # 查看帮助信息
   run.bat --help
   
   # 预览重命名效果（推荐先运行此命令）
   run.bat /path/to/music --dry-run
   
   # 执行重命名
   run.bat /path/to/music
   
   # 显示详细日志
   run.bat /path/to/music --verbose
   ```

### 方法2：手动设置虚拟环境

1. **创建虚拟环境**

   ```cmd
   # Windows
   python -m venv .venv
   
   # Linux/Mac
   python -m venv .venv
   ```

2. **激活虚拟环境**

   ```cmd
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   ```

3. **安装依赖**

   ```cmd
   pip install -r requirements.txt
   ```

4. **运行程序**

   ```cmd
   python audio_renamer.py --help
   ```

## 安装依赖

在虚拟环境中安装：

```bash
pip install -r requirements.txt
```

或者直接安装：

```bash
pip install mutagen>=1.45.0
```

## 使用方法

### 基本用法

```bash
python audio_renamer.py /path/to/music
```

### 常用选项

```bash
# 预览模式（不实际重命名，只显示将要进行的操作）
python audio_renamer.py /path/to/music --dry-run

# 不递归处理子目录
python audio_renamer.py /path/to/music --no-recursive

# 显示详细日志
python audio_renamer.py /path/to/music --verbose

# 组合使用
python audio_renamer.py /path/to/music --dry-run --verbose --no-recursive
```

### 帮助信息

```bash
python audio_renamer.py --help
```

## 项目文件结构

```
filerenamer/
├── audio_renamer.py    # 主程序文件
├── requirements.txt    # 依赖列表（mutagen库）
├── setup.bat          # Windows环境自动设置脚本
├── run.bat            # Windows程序运行脚本
├── .venv/             # 虚拟环境目录（运行setup.bat后创建）
└── README.md          # 说明文档
```

## 支持的音频格式

- MP3 (.mp3)
- FLAC (.flac)
- M4A/AAC (.m4a, .aac)
- OGG (.ogg)
- WMA (.wma)
- WAV (.wav)

## 重命名规则

程序会从音频文件的元数据中读取：

- **标题 (Title)**：音频的曲目名称
- **作者/艺术家 (Artist)**：演唱者或创作者

### 重命名格式

1. **完整信息**：`标题 - 作者.扩展名`
   - 例如：`平凡之路 - 朴树.mp3`

2. **只有标题**：`标题.扩展名`
   - 例如：`平凡之路.mp3`

3. **只有作者**：`Unknown - 作者.扩展名`
   - 例如：`Unknown - 朴树.mp3`

4. **都没有信息**：`Unknown Artist.扩展名`
   - 例如：`Unknown Artist.mp3`

### 文件名处理

- **非法字符清理**：自动移除或替换Windows文件系统不允许的字符 `<>:"/\|?*`
- **长度限制**：文件名长度限制在200字符以内
- **空格处理**：自动清理文件名前后的空格和点号
- **重复检查**：如果目标文件名已存在，跳过该文件避免覆盖

## 使用示例

### 示例1：预览重命名效果

```cmd
# 预览当前目录的所有音频文件（推荐先执行）
run.bat . --dry-run --verbose
```

### 示例2：重命名指定目录

```cmd
# 重命名D盘音乐目录中的所有音频文件
run.bat D:\Music
```

### 示例3：只处理当前目录

```cmd
# 不递归处理子目录，只处理当前目录
run.bat . --no-recursive
```

### 示例4：组合使用多个选项

```cmd
# 预览模式 + 详细日志 + 不递归
run.bat . --dry-run --verbose --no-recursive
```

## 注意事项

1. **备份重要文件**：建议在重命名前备份重要的音频文件
2. **预览优先**：始终先使用 `--dry-run` 参数预览重命名效果
3. **元数据依赖**：程序依赖音频文件的元数据，如果文件缺少元数据可能无法正确重命名
4. **权限要求**：确保对目标目录有读写权限
5. **日志查看**：使用 `--verbose` 参数查看详细的处理过程

## 故障排除

### 批处理脚本问题

**Q: 运行setup.bat时出现"命令语法不正确"错误**
A: 确保在Windows命令提示符（cmd）中运行，而不是在PowerShell中。或者双击setup.bat文件运行。

**Q: 出现编码错误或乱码**
A: 脚本已设置UTF-8编码，如果仍有问题，请确保Windows版本支持UTF-8。

**Q: 提示"虚拟环境不存在"**
A: 确保先运行setup.bat成功创建虚拟环境，再运行run.bat。

### 程序运行问题

**Q: 程序无法读取某些音频文件的信息？**
A: 可能是因为：
- 文件损坏或格式不支持
- 音频文件缺少元数据标签
- 文件被其他程序占用

**Q: 重命名后的文件名出现乱码？**
A: 可能是因为元数据编码问题，建议检查音频文件的标签信息。

**Q: 如何撤销重命名操作？**
A: 程序本身不提供撤销功能，建议：
- 在重命名前备份重要文件
- 使用文件恢复软件
- 手动根据日志信息恢复文件名

**Q: 提示"找不到Python"**
A: 请先安装Python 3.6+，并确保将其添加到系统PATH环境变量。

## 技术依赖

- **Python 3.6+**
- **mutagen 1.45.0+**：用于读取音频文件元数据

## 许可证

本项目采用MIT许可证。
