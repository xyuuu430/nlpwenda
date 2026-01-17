import http.client
import json

conn = http.client.HTTPSConnection("ark.cn-beijing.volces.com")
payload = json.dumps({
  "model": "doubao-seed-1-6-251015",  # 改成和界面一致的模型名
  "max_completion_tokens": 65535,
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful assistant."
    },
    {
      "role": "user",
      "content": "王翔宇是什么意思？"
    }
  ]
})
headers = {
  'Authorization': 'Bearer 2ab986e7-728c-486f-87b5-9db05c4cb501',  # 替换成你自己的Key
  'Content-Type': 'application/json'
}
conn.request("POST", "/api/v3/chat/completions", payload, headers)
res = conn.getresponse()
data = res.read()
print(data.decode("utf-8"))