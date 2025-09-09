import requests
from bs4 import BeautifulSoup

def get_gold_price_from_goldtraders():
    """ดึงข้อมูลราคาทองคำจากเว็บไซต์สมาคมค้าทองคำ."""

    url = "https://www.goldtraders.or.th/"
    try:
        response = requests.get(url)
        response.raise_for_status()  # ตรวจสอบ HTTP status code
        soup = BeautifulSoup(response.content, "html.parser")

        # ค้นหาข้อมูลราคาทองคำจาก HTML (ต้องตรวจสอบโครงสร้าง HTML ของเว็บไซต์)
        gold_table = soup.find("table", {"class": "table table-bordered"})
        rows = gold_table.find_all("tr")

        # ดึงข้อมูลราคาทองคำแท่งและทองรูปพรรณ (ต้องปรับปรุงตามโครงสร้าง HTML)
        gold_bar = rows[1].find_all("td")
        gold_jewelry = rows[2].find_all("td")

        # สร้าง dictionary เพื่อเก็บข้อมูลราคาทองคำ
        gold_data = {
            "ทองคำแท่ง": {
                "รับซื้อ": gold_bar[1].text.strip(),
                "ขายออก": gold_bar[2].text.strip(),
            },
            "ทองรูปพรรณ": {
                "รับซื้อ": gold_jewelry[1].text.strip(),
                "ขายออก": gold_jewelry[2].text.strip(),
            },
        }

        return gold_data

    except requests.exceptions.RequestException as e:
        print(f"เกิดข้อผิดพลาดในการดึงข้อมูล: {e}")
        return None
    except AttributeError:
        print("ไม่พบข้อมูลราคาทองคำในโครงสร้าง HTML ของเว็บไซต์")
        return None

def display_gold_price(gold_data):
    """แสดงข้อมูลราคาทองคำในรูปแบบที่อ่านง่าย."""

    if gold_data:
        print("ราคาทองคำวันนี้จากสมาคมค้าทองคำ")
        print("--------------------")
        print(f"ทองคำแท่ง รับซื้อ: {gold_data['ทองคำแท่ง']['รับซื้อ']} บาท")
        print(f"ทองคำแท่ง ขายออก: {gold_data['ทองคำแท่ง']['ขายออก']} บาท")
        print(f"ทองรูปพรรณ รับซื้อ: {gold_data['ทองรูปพรรณ']['รับซื้อ']} บาท")
        print(f"ทองรูปพรรณ ขายออก: {gold_data['ทองรูปพรรณ']['ขายออก']} บาท")
    else:
        print("ไม่สามารถดึงข้อมูลราคาทองคำได้")

if __name__ == "__main__":
    gold_data = get_gold_price_from_goldtraders()
    display_gold_price(gold_data)