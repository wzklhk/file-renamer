#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频文件重命名工具
将音频文件重命名为"标题+作者"的格式
"""

import sys
from pathlib import Path

# Add the package to the path so we can import it
sys.path.insert(0, str(Path(__file__).parent))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频文件重命名工具
将音频文件重命名为"标题+作者"的格式
"""

import sys
from pathlib import Path

# Ensure package can be imported when running the script directly
sys.path.insert(0, str(Path(__file__).parent))

try:
    from filerenamer.cli.main import main
except ImportError:
    print("错误: 无法导入filerenamer模块")
    print("请确保所有文件都在正确的位置")
    sys.exit(1)


if __name__ == "__main__":
    main()