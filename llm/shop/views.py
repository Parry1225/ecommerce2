import json
import os
from dotenv import load_dotenv

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def index(request):
    services = [
        {
            "icon": "🔮",
            "category": "塔羅占卜",
            "name": "命運塔羅解析",
            "description": "以牌陣探索近期感情、學業與人生方向，適合正處於選擇路口的你。",
            "price": 1200,
        },
        {
            "icon": "✨",
            "category": "能量療癒",
            "name": "光能淨化儀式",
            "description": "整理近期混亂情緒與低迷能量，幫助你重新找回內在平衡與穩定。",
            "price": 1500,
        },
        {
            "icon": "🌙",
            "category": "星座運勢",
            "name": "本命星盤解讀",
            "description": "從出生星盤看個性特質、人際相處模式與未來成長方向。",
            "price": 1800,
        },
        {
            "icon": "💎",
            "category": "高級諮詢",
            "name": "VIP 人生指引",
            "description": "綜合塔羅、星盤與流年趨勢，提供完整的人生規劃與行動建議。",
            "price": 3200,
        },
        {
            "icon": "🕯️",
            "category": "情感關係",
            "name": "愛情關係占卜",
            "description": "針對曖昧、交往、復合與感情走向進行細緻分析，找出最適合你的選擇。",
            "price": 1400,
        },
        {
            "icon": "📜",
            "category": "流年分析",
            "name": "年度命運卷軸",
            "description": "從今年整體運勢、重要月份與關鍵機會切入，提前掌握節奏。",
            "price": 2000,
        },
        {
            "icon": "🌟",
            "category": "學業前途",
            "name": "學業與志向諮詢",
            "description": "適合學生與年輕族群，協助釐清讀書方向、比賽壓力與未來目標。",
            "price": 1300,
        },
        {
            "icon": "🗝️",
            "category": "祕法專區",
            "name": "靈感啟示占問",
            "description": "協助你釐清卡住的問題，從混沌之中找出突破口與新答案。",
            "price": 1600,
        },
    ]
    return render(request, "shop/index.html", {"services": services})


@require_POST
def chat_api(request):
    try:
        data = json.loads(request.body)
        user_message = (data.get("message") or "").strip()

        if not user_message:
            return JsonResponse({"error": "訊息不能為空。"}, status=400)

        prompt = f"""
你是「命運之輪」網站右下角的 AI 諮詢小幫手。
請用繁體中文、溫柔、簡潔的方式回覆。
你的工作是先理解使用者需求，再推薦適合的網站服務。
回答長度控制在 80~180 字。

網站服務：
1. 命運塔羅解析：近期感情、學業、人生方向
2. 光能淨化儀式：情緒混亂、低迷能量
3. 本命星盤解讀：個性特質、人際模式、未來方向
4. VIP 人生指引：綜合型深度諮詢
5. 愛情關係占卜：曖昧、交往、復合
6. 年度命運卷軸：年度運勢與關鍵月份
7. 學業與志向諮詢：學習壓力、未來目標
8. 靈感啟示占問：釐清卡住問題、找突破口

使用者問題：
{user_message}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        reply = response.text if getattr(response, "text", None) else "我先陪你整理一下方向，你可以再多告訴我一點。"
        return JsonResponse({"reply": reply})

    except Exception as e:
        return JsonResponse({"error": f"系統忙碌中：{str(e)}"}, status=500)