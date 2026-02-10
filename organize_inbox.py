#!/usr/bin/env python3
"""
YouTube Inbox Organizer - Move videos into category folders
"""

import os
import shutil
from pathlib import Path

# Base directory
INBOX_DIR = Path("/Users/user/clawd/youtube-inbox/")

# Category folders
CATEGORIES = [
    "개발",
    "비즈니스",
    "디자인",
    "마케팅",
    "교육"
]

# Category mapping based on file tags
CATEGORY_MAPPING = {
    # 개발
    "ai-control-computer-openclaw-safe-docker.md": "개발",
    "lm-studio-ollama-gui-app.md": "개발",
    "openclaw-9-morning-automations-4-wild-builds.md": "개발",
    "google-anti-gravity-full-stack-explained.md": "개발",
    "google-forms-quiz-plugin.md": "개발",
    "google-forms-quiz-plugin-2.md": "개발",  # Duplicate handling
    "google-anti-gravity-video-cloning.md": "마케팅",
    "antigravity-opencode-free-vibecoding.md": "디자인",

    # 비즈니스
    "ai-era-leadership-growth-30-40s.md": "비즈니스",
    "top-9-ai-trends-2026-investment.md": "비즈니스",
    "one-person-companies-future-of-work.md": "비즈니스",
    "openclaw-moltbot-full-course-ai-architecture.md": "비즈니스",
    "1in-ceo-education-designers-creators.md": "비즈니스",
    "openclaw-uses-cases-9-automations-4-wild-builds.md": "비즈니스",

    # 교육
    "1in-ceo-education-designers-creators-2.md": "교육",

    # 마케팅
    "google-anti-gravity-can-now-clone-and-edit-videos.md": "마케팅",
    "google-anti-gravity-video-cloning.md": "마케팅"
}

def ensure_categories():
    """Create category folders if they don't exist"""
    for category in CATEGORIES:
        category_path = INBOX_DIR / category
        category_path.mkdir(parents=True, exist_ok=True)
        print(f"✅ 폴더 생성: {category_path}")

def organize_videos():
    """
    Move videos into category folders based on CATEGORY_MAPPING
    """
    print("🚀 아카이빙 시작...")

    # First, ensure all category folders exist
    ensure_categories()

    moved_count = 0
    skipped_count = 0

    # Get all .md files
    md_files = list(INBOX_DIR.glob("*.md"))

    for file_path in md_files:
        file_name = file_path.name

        # Check if file is in mapping
        if file_name in CATEGORY_MAPPING:
            target_category = CATEGORY_MAPPING[file_name]
            target_dir = INBOX_DIR / target_category

            # Move file
            try:
                shutil.move(str(file_path), str(target_dir))
                print(f"📦 이동: {file_name} -> {target_category}/")
                moved_count += 1
            except Exception as e:
                print(f"❌ 이동 실패: {file_name} - {e}")
                skipped_count += 1

        else:
            # Keep catch-all or summary files in root
            # print(f"📦 유지: {file_name} (분류 안함)")
            pass

    print(f"\n{'='*60}")
    print(f"📊 완료 현황:")
    print(f"   이동: {moved_count}개")
    print(f"   건너�: {skipped_count}개")
    print(f"{'='*60}")

    return moved_count, skipped_count

if __name__ == '__main__':
    print("=" * 60)
    print("📁 YouTube Inbox 아카이빙 도구")
    print("=" * 60)
    print()

    result = organize_videos()

    print(f"\n🎉 아카이빙 완료! {result[0]}개 영상이 카테고리별로 정리되었습니다.")
    print(f"   Inbox: {INBOX_DIR}")
    print(f"   카테고리: {', '.join(CATEGORIES)}")
