#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# generate_json.py
# 功能：根据 wav 文件夹生成包含 utt_id 和 keyword_id 的 JSON 文件

import os
import json
import argparse

def main():
    parser = argparse.ArgumentParser(description="Generate JSON file from wav directory.")
    parser.add_argument('wav_dir', type=str, help='Directory containing .wav files')
    parser.add_argument('output_json', type=str, help='Output JSON file path')
    parser.add_argument('--keyword_id', type=int, default=5,
                        help='Keyword ID to assign to all utterances (default: 5)')
    args = parser.parse_args()

    # 检查 wav_dir 是否存在
    if not os.path.isdir(args.wav_dir):
        raise ValueError(f"Directory not found: {args.wav_dir}")

    # 获取所有 .wav 文件
    entries = []
    for filename in sorted(os.listdir(args.wav_dir)):
        if filename.lower().endswith('.wav'):
            utt_id = os.path.splitext(filename)[0]  # 去掉 .wav 后缀
            entries.append({
                "utt_id": utt_id,
                "keyword_id": args.keyword_id
            })

    # 写入 JSON 文件
    with open(args.output_json, 'w', encoding='utf-8') as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)

    print(f"Successfully generated {len(entries)} entries in {args.output_json}")

if __name__ == "__main__":
    main()