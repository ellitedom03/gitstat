#!/usr/bin/env python3
"""GitStat — Quick git repository statistics. Author: HamdenTwins Digital. MIT. v1.0.0"""
import sys, os, argparse, subprocess
from collections import Counter
from datetime import datetime
V="1.0.0"

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()

def main():
    p = argparse.ArgumentParser(description=f"GitStat v{V}")
    p.add_argument("--days",type=int,default=30,help="Days to analyze")
    a = p.parse_args()
    
    if not os.path.exists(".git"): print("Not a git repo"); sys.exit(1)
    
    print(f"GitStat v{V}\n")
    
    # Basic stats
    commits = run("git rev-list --count HEAD")
    branches = run("git branch | wc -l")
    tags = run("git tag | wc -l")
    print(f"  Commits:  {commits}")
    print(f"  Branches: {branches}")
    print(f"  Tags:     {tags}")
    
    # Recent activity
    since = f"--since='{a.days} days ago'"
    recent = run(f"git log {since} --oneline | wc -l")
    print(f"\n  Last {a.days} days: {recent} commits")
    
    # Top authors
    authors = run(f"git log {since} --format='%an'").split('\n')
    if authors[0]:
        print(f"\n  Top authors:")
        for author, count in Counter(authors).most_common(5):
            print(f"    {author:25s} {count} commits")
    
    # Files changed
    files = run(f"git log {since} --format='' --name-only").split('\n')
    files = [f for f in files if f.strip()]
    if files:
        print(f"\n  Files changed: {len(files)}")

if __name__=="__main__": main()
