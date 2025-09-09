// แทนที่ YOUR_API_KEY ด้วย API key ของคุณ
const apiKey = 'goldapi-rhzujsm7pswhq5-io';
const apiUrl = `https://www.goldapi.io/api/XAU/THB?api_key=${apiKey}`;

function updateGoldPrice() {
    fetch(apiUrl)
        .then(response => {
            if (!response.ok) {
                throw new Error('เกิดข้อผิดพลาดในการดึงข้อมูล: ' + response.status);
            }
            return response.json();
        })
        .then(data => {
            if (!data || !data.price || !data.timestamp) {
                throw new Error('ข้อมูลจาก API ไม่ถูกต้อง');
            }

            const goldPrice = data.price;
            const date = new Date(data.timestamp * 1000).toLocaleString('th-TH', {
                year: 'numeric',
                month: 'long',
                day: 'numeric',
                hour: 'numeric',
                minute: 'numeric',
                second: 'numeric'
            });

            document.getElementById('date').textContent = 'ประกาศ ณ วันที่: ' + date;
            document.getElementById('gold-bar-sell').textContent = goldPrice.toFixed(2);
            document.getElementById('gold-bar-buy').textContent = (goldPrice * 0.99).toFixed(2);
            document.getElementById('gold-jewelry-sell').textContent = (goldPrice * 1.01).toFixed(2);
            document.getElementById('gold-jewelry-buy').textContent = (goldPrice * 0.98).toFixed(2);
        })
        .catch(error => {
            console.error(error);
            document.getElementById('date').textContent = 'ไม่สามารถดึงข้อมูลราคาทองคำได้';
        });
}

updateGoldPrice();
setInterval(updateGoldPrice, 60000);