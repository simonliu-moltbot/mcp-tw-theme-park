import httpx
import pandas as pd
import io
import sys
try:
    from config import ACTIVITY_URL, PARK_INFO_URL, USER_AGENT
except ImportError:
    from .config import ACTIVITY_URL, PARK_INFO_URL, USER_AGENT


async def fetch_csv_data(url: str):
    async with httpx.AsyncClient(follow_redirects=True) as client:
        try:
            response = await client.get(url, headers={"User-Agent": USER_AGENT}, timeout=20.0)
            response.raise_for_status()
            # Taiwan open data often uses Big5 or CP950, but many are now UTF-8. 
            # We'll try to detect or fallback.
            content = response.content
            try:
                decoded = content.decode('utf-8-sig')
            except UnicodeDecodeError:
                decoded = content.decode('cp950', errors='replace')
            
            df = pd.read_csv(io.StringIO(decoded))
            return df
        except Exception as e:
            print(f"Error fetching data from {url}: {e}", file=sys.stderr)
            return None

async def get_theme_parks():
    df = await fetch_csv_data(PARK_INFO_URL)
    if df is None:
        return []
    # Columns: 編號, 名稱, 地址, ...
    return df.to_dict(orient='records')

async def get_activities():
    df = await fetch_csv_data(ACTIVITY_URL)
    if df is None:
        return []
    # Columns: 年度, 活動好康名稱, 活動好康內容, 活動好康期間, 優惠人數, 效益
    return df.to_dict(orient='records')

async def search_park_by_name(keyword: str):
    parks = await get_theme_parks()
    return [p for p in parks if keyword in p.get('名稱', '')]

async def search_activities_by_keyword(keyword: str):
    activities = await get_activities()
    return [a for a in activities if keyword in a.get('活動好康名稱', '') or keyword in a.get('活動好康內容', '')]
