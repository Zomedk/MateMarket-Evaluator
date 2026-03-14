from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 硬编码的结论数据
STRATEGIES = {
    "优质适配型": "婚恋市场竞争力强，硬件/软件/潜件无明显短板，机会大于威胁。建议：聚焦“价值观匹配”，避免因“选择过多”忽视核心需求，可主动筛选同层次高适配人群。",
    "潜力均衡型": "有突出优势（如软件强或潜件佳），但存在少量短板（如硬件普通）。建议：强化优势标签（如“情绪稳定”“成长型”），通过兴趣社群/精准平台吸引欣赏自身特质的人，规避过度关注“短板”的群体。",
    "待优化型": "优势与劣势并存（如硬件尚可但软件弱，或反之），机会与威胁持平。建议：优先改善“可提升的劣势”（如沟通模式、婚恋观），明确“核心优势”（如“原生家庭无负担”），缩小择偶范围，锁定能包容短板的群体。",
    "风险较高型": "劣势明显（如经济压力大+情绪管理差），外部威胁较大（如年龄敏感+竞争激烈）。建议：先通过1-2年自我提升（如稳定职业、优化情绪模式）降低风险，择偶时侧重“务实型”伴侣（如重视“踏实过日子”而非高要求），避免与“高门槛群体”硬匹配。",
    "需深度调整型": "多项核心劣势突出，机会少且威胁大（如经济负债+沟通障碍+圈层狭窄）。建议：暂停盲目择偶，优先解决“基础性问题”（如改善经济状况、通过心理咨询优化情感模式），待状态稳定后再进入市场。"
}

def get_level(score):
    if score >= 80: return "优质适配型"
    elif score >= 60: return "潜力均衡型"
    elif score >= 40: return "待优化型"
    elif score >= 20: return "风险较高型"
    else: return "需深度调整型"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    # 获取四部分分数
    s_score = sum(data.get('strengths', []))
    o_score = sum(data.get('opportunities', []))
    w_score = sum(data.get('weaknesses', []))
    t_score = sum(data.get('threats', []))
    
    # 最终得分公式：优势 + 机会 - 劣势 - 威胁
    final_score = s_score + o_score - w_score - t_score
    # 修正分数区间在0-100（根据你的规则，负分或超100理论上可能，这里做下限保护）
    final_score = max(0, min(100, final_score))
    
    level = get_level(final_score)
    analysis = STRATEGIES[level]
    
    return jsonify({
        "score": final_score,
        "level": level,
        "analysis": analysis
    })

if __name__ == '__main__':
    app.run(debug=True)