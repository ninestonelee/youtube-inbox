#!/usr/bin/env python3
"""
YouTube Inbox 아카이빙 스크립트
인박스에 있는 유튜브 요약 파일들을 날짜별로 아카이빙
"""

import os
import re
import shutil
from pathlib import Path
from datetime import datetime

INBOX_DIR = Path("/Users/user/clawd/youtube-inbox")

def parse_date_from_file(filepath):
    """파일의 frontmatter에서 날짜 파싱"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # frontmatter에서 date 추출
        if content.startswith("---"):
            try:
                end_idx = content.index("---", 3)
                frontmatter_text = content[3:end_idx]
                for line in frontmatter_text.split("\n"):
                    if "date:" in line:
                        date_str = line.split(":", 1)[1].strip().strip('"\'')
                        return date_str
            except:
                pass

        # 파일명에서 날짜 추출 (YYYY-MM-DD 형식)
        match = re.search(r'(\d{4}-\d{2}-\d{2})', filepath.stem)
        if match:
            return match.group(1)

        # 파일 수정시간 사용
        stat = filepath.stat()
        return datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d')

    except:
        return "unknown"

def archive_files():
    """파일들 아카이빙"""

    # 모든 md 파일 (서브 폴더 제외, 이미 아카이빙된 폴더 제외)
    md_files = []
    for md_file in INBOX_DIR.glob("*.md"):
        # master 파일 등 제외
        if any(x in md_file.name.lower() for x in ["master", "playlist", "script", "organize", "manage", "organize_inbox", "batch-process", "ar-300", "claude-mem"]):
            continue
        md_files.append(md_file)

    print(f"📁 총 {len(md_files)}개의 파일을 아카이빙합니다.\n")

    # 파일별로 처리
    archived_count = 0
    for md_file in md_files:
        date_str = parse_date_from_file(md_file)

        # 날짜 형식 확인 (YYYY-MM-DD)
        if date_str == "unknown":
            print(f"⚠️ 날짜를 찾을 수 없습니다: {md_file.name}")
            continue

        # 날짜 폴더 생성
        date_folder = INBOX_DIR / date_str
        date_folder.mkdir(exist_ok=True)

        # 파일 이동
        if md_file.parent == date_folder:
            print(f"  ✓ 이미 아카이빙됨: {md_file.name}")
            continue

        target_path = date_folder / md_file.name
        shutil.move(str(md_file), str(target_path))
        print(f"  ✓ {date_str}: {md_file.name}")
        archived_count += 1

    print(f"\n✅ {archived_count}개의 파일이 아카이빙되었습니다.")

    # 통계 출력
    date_folders = sorted([d for d in INBOX_DIR.iterdir() if d.is_dir() and re.match(r'\d{4}-\d{2}-\d{2}', d.name)], reverse=True)
    print(f"\n📊 날짜별 폴더 ({len(date_folders)}개):")
    for folder in date_folders[:10]:  # 최신 10개만
        count = len(list(folder.glob("*.md")))
        print(f"  • {folder.name}: {count}개 파일")
    if len(date_folders) > 10:
        print(f"  ... 외 {len(date_folders) - 10}개")

if __name__ == '__main__':
    archive_files()
