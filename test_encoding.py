#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试中文编码修复功能
"""

from pathlib import Path
from audio_renamer import get_audio_metadata, fix_encoding

def test_encoding_fix():
    #!/usr/bin/env python3
    # -*- coding: utf-8 -*-
    """
    测试中文编码修复功能
    """

    from pathlib import Path
    from filerenamer.core import get_audio_metadata
    from filerenamer.utils import fix_encoding


    def test_encoding_fix():
        """测试编码修复功能"""
        # 模拟乱码字符串
        garbled_text = "µÚ40ºÅ½»ÏìÇú - ´¿ÒôÀÖ"

        print("原始乱码文本:", garbled_text)
        fixed_text = fix_encoding(garbled_text)
        print("修复后文本:", fixed_text)

        # 测试其他编码问题
        test_cases = [
            "µÚ40ºÅ½»ÏìÇú",
            "´¿ÒôÀÖ",
            "正常中文文本",
            "English text",
            ""
        ]

        print("\n测试各种编码情况:")
        for i, test in enumerate(test_cases):
            fixed = fix_encoding(test)
            print(f"测试 {i+1}: '{test}' -> '{fixed}'")


    def test_audio_metadata():
        """测试音频元数据读取"""
        # 这里可以测试实际的音频文件
        print("\n如需测试实际音频文件，请将音频文件路径作为参数传入")
        print("例如: python test_encoding.py /path/to/your/audio.mp3")


    if __name__ == "__main__":
        test_encoding_fix()
        test_audio_metadata()