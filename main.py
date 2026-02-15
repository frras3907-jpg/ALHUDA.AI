import os
from flask import Flask, render_template_string, request, jsonify
import openai

app = Flask(__name__)

# ضع مفتاح Z.ai الذي حصلت عليه هنا
ZAI_API_KEY = "996605e61ee449a1adc5f4521d2282fe.HPJ8VTiq1xbRxXdP"
client = openai.OpenAI(api_key=ZAI_API_KEY, base_url="https://open.bigmodel.cn/api/paas/v4/")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>ALHUDA.AI - المنصة الذكية</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body { background: #0a0a0a; color: #fff; font-family: sans-serif; }
        .glass { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(15px); border: 1px solid rgba(255,255,255,0.1); }
    </style>
</head>
<body class="p-4 md:p-10">
    <div class="max-w-4xl mx-auto">
        <div class="glass p-8 rounded-3xl mb-6 text-center">
            <h1 class="text-4xl font-black bg-gradient-to-l from-blue-400 to-emerald-400 bg-clip-text text-transparent">ALHUDA.AI</h1>
            <p class="text-gray-400 mt-2">نظام فائق لتوليد المواقع، البرزنتيشن، والمحادثة</p>
        </div>
        
        <div id="screen" class="glass p-6 rounded-3xl min-h-[400px] mb-6 overflow-y-auto max-h-[600px]">
            <div class="text-blue-300">● النظام جاهز.. اطلب أي شيء بالعربية</div>
        </div>

        <div class="flex gap-3">
            <input type="text" id="userInput" class="flex-1 bg-white/5 p-5 rounded-2xl outline-none border border-white/10 focus:border-blue-500" placeholder="مثلاً: صمم لي موقعاً لمصمم جرافيك...">
            <button onclick="askAI()" class="bg-blue-600 px-8 py-5 rounded-2xl font-bold hover:scale-105 transition">توليد</button>
        </div>
    </div>

    <script>
        async function askAI() {
            const input = document.getElementById('userInput');
            const screen = document.getElementById('screen');
            if(!input.value) return;

            const prompt = input.value;
            screen.innerHTML += `<div class="mt-4 text-gray-400">أنت: ${prompt}</div>`;
            input.value = '';

            const res = await fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({prompt: prompt})
            });
            const data = await res.json();

            if(data.result.includes('<!DOCTYPE html>')) {
                screen.innerHTML += `<div class="mt-4 p-2 bg-white text-black rounded font-bold text-center">تم إنشاء الموقع:</div>
                <iframe srcdoc="${data.result.replace(/"/g, '&quot;')}" class="w-full h-[500px] mt-2 rounded-xl border-none"></iframe>`;
            } else {
                screen.innerHTML += `<div class="mt-4 text-emerald-400 bg-white/5 p-4 rounded-xl border border-white/5">${data.result}</div>`;
            }
            screen.scrollTop = screen.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home(): return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    prompt = request.json.get('prompt')
    response = client.chat.completions.create(
        model="glm-4",
        messages=[
            {"role": "system", "content": "أنت نظام ذكاء اصطناعي محترف. إذا طلب المستخدم موقعاً، أعطه كود HTML/CSS كامل داخل ردك فوراً."},
            {"role": "user", "content": prompt}
        ]
    )
    return jsonify({"result": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
  
