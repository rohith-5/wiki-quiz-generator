"""
Script to generate sample JSON outputs for all test URLs

This script:
1. Starts the backend server
2. Generates quizzes for all URLs in test_urls.txt
3. Saves API responses as JSON files in sample_data/sample_outputs/
4. Creates a summary report
"""

import requests
import json
import time
from pathlib import Path
from typing import Dict, Any
import sys

# Configuration
# For local development:
# BACKEND_URL = "http://localhost:8000"
# For deployed backend (update with your Render URL):
BACKEND_URL = "http://localhost:8000"  # Change to https://your-backend.onrender.com

TEST_URLS_FILE = Path("sample_data/test_urls.txt")
OUTPUT_DIR = Path("sample_data/sample_outputs")
HEALTH_CHECK_RETRIES = 30
HEALTH_CHECK_DELAY = 2  # seconds

def check_backend_health() -> bool:
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def wait_for_backend():
    """Wait for backend to be ready"""
    print("🔍 Checking backend health...")
    for i in range(HEALTH_CHECK_RETRIES):
        if check_backend_health():
            print("✅ Backend is ready!")
            return True
        print(f"   Waiting for backend... ({i+1}/{HEALTH_CHECK_RETRIES})")
        time.sleep(HEALTH_CHECK_DELAY)
    return False

def read_test_urls() -> list[str]:
    """Read URLs from test_urls.txt"""
    if not TEST_URLS_FILE.exists():
        print(f"❌ File not found: {TEST_URLS_FILE}")
        sys.exit(1)
    
    with open(TEST_URLS_FILE, 'r') as f:
        urls = [line.strip() for line in f if line.strip() and line.startswith('http')]
    
    print(f"📋 Found {len(urls)} test URLs")
    return urls

def sanitize_filename(url: str) -> str:
    """Convert URL to safe filename"""
    # Extract article name from URL
    article = url.split('/wiki/')[-1]
    # Replace special chars
    article = article.replace('(', '').replace(')', '').replace('_', '-').lower()
    return f"{article}.json"

def generate_quiz(url: str) -> Dict[Any, Any]:
    """Generate quiz via API"""
    print(f"\n📝 Generating quiz for: {url}")
    
    try:
        response = requests.post(
            f"{BACKEND_URL}/api/generate-quiz",
            json={"url": url},
            timeout=120  # 2 minutes timeout
        )
        
        if response.status_code == 201:
            print(f"   ✅ Success!")
            return response.json()
        else:
            print(f"   ❌ Error: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        print(f"   ⏱️ Timeout - quiz generation took too long")
        return None
    except Exception as e:
        print(f"   ❌ Exception: {str(e)}")
        return None

def save_json(data: Dict[Any, Any], filename: str):
    """Save data as JSON file"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    filepath = OUTPUT_DIR / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"   💾 Saved to: {filepath}")

def create_summary_report(results: list[Dict[str, Any]]):
    """Create summary report"""
    report_path = OUTPUT_DIR / "GENERATION_REPORT.md"
    
    successful = [r for r in results if r['success']]
    failed = [r for r in results if not r['success']]
    
    report = f"""# Sample Data Generation Report

## Summary
- **Total URLs**: {len(results)}
- **Successful**: {len(successful)}
- **Failed**: {len(failed)}
- **Success Rate**: {len(successful)/len(results)*100:.1f}%
- **Generated**: {time.strftime('%Y-%m-%d %H:%M:%S')}

## Successful Generations

"""
    
    for r in successful:
        report += f"""### {r['title']}
- **URL**: {r['url']}
- **Questions**: {r['question_count']}
- **File**: `{r['filename']}`

"""
    
    if failed:
        report += "\n## Failed Generations\n\n"
        for r in failed:
            report += f"- {r['url']}\n"
    
    report += """
## Files Generated

"""
    for r in successful:
        report += f"- [{r['filename']}]({r['filename']})\n"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n📊 Summary report saved to: {report_path}")

def main():
    """Main execution"""
    print("=" * 70)
    print("🎯 Sample JSON Output Generator")
    print("=" * 70)
    
    # Check backend
    if not wait_for_backend():
        print("\n❌ Backend is not running!")
        print("\n💡 Please start the backend server first:")
        print("   cd backend")
        print("   python -m uvicorn app.main:app --reload")
        sys.exit(1)
    
    # Read test URLs
    urls = read_test_urls()
    
    # Generate quizzes
    results = []
    
    for idx, url in enumerate(urls, 1):
        print(f"\n{'='*70}")
        print(f"Processing {idx}/{len(urls)}")
        print(f"{'='*70}")
        
        data = generate_quiz(url)
        
        if data:
            filename = sanitize_filename(url)
            save_json(data, filename)
            
            results.append({
                'success': True,
                'url': url,
                'title': data.get('title', 'Unknown'),
                'question_count': len(data.get('quiz', [])),
                'filename': filename
            })
        else:
            results.append({
                'success': False,
                'url': url,
                'title': 'Failed',
                'question_count': 0,
                'filename': None
            })
        
        # Delay between requests to avoid rate limiting
        if idx < len(urls):
            print(f"\n⏳ Waiting 5 seconds before next request...")
            time.sleep(5)
    
    # Create summary
    print("\n" + "="*70)
    create_summary_report(results)
    
    # Final summary
    successful = sum(1 for r in results if r['success'])
    print("\n" + "="*70)
    print(f"✨ Generation Complete!")
    print(f"   Total: {len(results)} | Success: {successful} | Failed: {len(results)-successful}")
    print("="*70)

if __name__ == "__main__":
    main()
