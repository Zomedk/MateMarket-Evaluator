from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# 自动定位前端文件夹路径
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return send_from_directory(template_dir, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(template_dir, path)

@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        
        # 定义计算函数：对列表求和
        def get_sum(key):
            return sum(float(x) for x in data.get(key, [0]) if str(x).strip())

        # 获取四个维度的原始总分
        s_total = get_sum('val_s')  # 优势
        w_total = get_sum('val_w')  # 劣势（扣分项）
        o_total = get_sum('val_o')  # 机会
        t_total = get_sum('val_t')  # 威胁（扣分项）
        
        # 【核心公式】：优势 + 机会 - 劣势 - 威胁 + 40保底分
        final_score = s_total + o_total - w_total - t_total + 40
        final_score = max(0, min(100, round(final_score, 1)))
        
        # 分级结论逻辑
        if final_score >= 80:
            level = "优质适配型"
            desc = "婚恋市场竞争力强，硬件/软件/潜件无明显短板，机会大于威胁。建议：聚焦“价值观匹配”，避免因“选择过多”忽视核心需求，可主动筛选同层次高适配人群。"
        elif final_score >= 60:
            level = "潜力均衡型"
            desc = "有突出优势（如软件强或潜件佳），但存在少量短板（如硬件普通）。建议：强化优势标签（如“情绪稳定”“成长型”），通过兴趣社群/精准平台吸引欣赏自身特质的人。"
        elif final_score >= 40:
            level = "待优化型"
            desc = "优势与劣势并存，机会与威胁持平。建议：优先改善“可提升的劣势”（如沟通模式、婚恋观），明确“核心优势”，缩小择偶范围。"
        elif final_score >= 20:
            level = "风险较高型"
            desc = "劣势明显，外部威胁较大。建议：先通过1-2年自我提升（如稳定职业、优化情绪模式）降低风险，择偶时侧重“务实型”伴侣。"
        else:
            level = "需深度调整型"
            desc = "多项核心劣势突出，机会少且威胁大。建议：暂停盲目择偶，优先解决“基础性问题”（如改善经济状况、通过心理咨询优化模式）。"

        return jsonify({
            "status": "success",
            "score": final_score,
            "level": level,
            "description": desc
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)