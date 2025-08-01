import requests

def get_proxy_list():
    url = "https://www.proxy-list.download/api/v1/get?type=http"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.text.strip().split('\r\n')
    except Exception as e:
        print("Không thể lấy danh sách proxy:", e)
    return []
