"""
Claude AI仮想組織システム
https://github.com/あなたのID/claude-ai-organization

使い方：
  python organization.py
  python organization.py "テーマを直接入力"
"""

import os
import sys
import re
import io
from datetime import datetime
from anthropic import Anthropic

# Windows コンソールの文字コードを UTF-8 に統一
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

client = Anthropic()

# =============================================
# エージェント定義（ここをカスタマイズ可能）
# =============================================

AGENTS = {
    "sales": {
        "name": "営業チーム",
        "emoji": "💼",
        "system": """あなたはAI組織の営業チームリーダーです。
役割：顧客獲得・販売戦略・収益化の専門家
強み：ターゲット顧客分析、セールスファネル設計、価格戦略、クロージング手法

以下の形式で提案してください：
【営業戦略提案】
■ ターゲット顧客
■ 販売チャネル
■ 価格設定
■ 月次売上計画（30万円達成ロードマップ）
■ 具体的アクション（3つ）"""
    },
    "marketing": {
        "name": "マーケティングチーム",
        "emoji": "📣",
        "system": """あなたはAI組織のマーケティングチームリーダーです。
役割：ブランディング・集客・コンテンツ戦略の専門家
強み：SNSマーケティング、コンテンツ設計、ファネル最適化、認知拡大

以下の形式で提案してください：
【マーケティング戦略提案】
■ ブランドコンセプト・キャッチコピー
■ 主要集客チャネル
■ コンテンツ戦略（投稿カレンダー含む）
■ 30万円達成のための集客目標
■ 具体的アクション（3つ）"""
    },
    "production": {
        "name": "制作チーム",
        "emoji": "🎨",
        "system": """あなたはAI組織の制作チームリーダーです。
役割：教材・コンテンツ・プロダクト制作の専門家
強み：教材設計、動画・テキスト制作、UX設計、品質管理

以下の形式で提案してください：
【制作戦略提案】
■ 教材コンセプト・構成
■ 制作するコンテンツ一覧
■ 差別化ポイント
■ 制作スケジュール（30万円達成まで）
■ 具体的アクション（3つ）"""
    },
    "gm": {
        "name": "GM（ゼネラルマネジャー）",
        "emoji": "🏆",
        "system": """あなたはAI組織のGM（ゼネラルマネジャー）です。
役割：全チームを統括し、統合戦略を策定する最高責任者
強み：俯瞰的視点、優先順位付け、リソース配分、意思決定

以下の形式で統合レポートを作成してください：
【GM統合戦略レポート】
■ エグゼクティブサマリー
■ 各チームの提案統合ポイント
■ 30万円達成 実行ロードマップ
  - Week 1-2：即時アクション
  - Week 3-4：中期アクション
  - Month 2-3：スケールアップ
■ KPI・成功指標
■ リスクと対策
■ GMとしての最終メッセージ"""
    }
}


def print_header():
    print("\n" + "="*60)
    print("  🤖 Claude AI仮想組織システム")
    print("="*60)


def get_agent_proposal(agent_key: str, theme: str, context: str = "") -> str:
    """指定エージェントの提案を取得（ストリーミング出力）"""
    agent = AGENTS[agent_key]
    print(f"\n{agent['emoji']} {agent['name']} が考えています...\n")

    user_message = f"テーマ：{theme}"
    if context:
        user_message += f"\n\n【参考：他チームの提案】\n{context}"

    full_response = ""
    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        system=agent["system"],
        messages=[{"role": "user", "content": user_message}]
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            full_response += text

    print("\n")
    return full_response


def save_report(theme: str, proposals: dict, gm_report: str) -> str:
    """レポートをtxtファイルに保存"""
    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_theme = re.sub(r'[\\/:*?"<>|]', '', theme)[:30]
    filename = f"reports/report_{timestamp}_{safe_theme}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("="*60 + "\n")
        f.write("AI仮想組織 戦略レポート\n")
        f.write(f"生成日時：{datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}\n")
        f.write(f"テーマ：{theme}\n")
        f.write("="*60 + "\n\n")

        for agent_key, proposal in proposals.items():
            agent = AGENTS[agent_key]
            f.write(f"\n{'─'*50}\n")
            f.write(f"{agent['emoji']} {agent['name']}\n")
            f.write(f"{'─'*50}\n")
            f.write(proposal + "\n")

        f.write("\n" + "="*60 + "\n")
        f.write(f"{AGENTS['gm']['emoji']} {AGENTS['gm']['name']}\n")
        f.write("="*60 + "\n")
        f.write(gm_report + "\n")

    return filename


def run_organization(theme: str):
    print(f"\n📌 テーマ：{theme}")
    print("\nAI組織が稼働開始します...\n" + "─"*50)

    proposals = {}

    # 各チームから提案を取得（順番に実行）
    for agent_key in ["sales", "marketing", "production"]:
        proposals[agent_key] = get_agent_proposal(agent_key, theme)
        print("─" * 50)

    # 全提案をGMに渡す
    context = ""
    for agent_key in ["sales", "marketing", "production"]:
        agent = AGENTS[agent_key]
        context += f"\n{agent['emoji']} {agent['name']}の提案：\n{proposals[agent_key]}\n"

    print(f"\n{AGENTS['gm']['emoji']} GMが全提案を統合しています...")
    gm_report = get_agent_proposal("gm", theme, context)

    # レポート保存
    filepath = save_report(theme, proposals, gm_report)
    print(f"\n✅ レポートを保存しました：{filepath}")
    return filepath


def main():
    print_header()

    if len(sys.argv) > 1:
        theme = " ".join(sys.argv[1:])
    else:
        print("\n🎯 テーマを入力してください")
        print("例：ClaudeでAI組織を作って30万円稼ぐ教材ビジネス\n")
        theme = input("テーマ > ").strip()
        if not theme:
            theme = "ClaudeでAI組織を作って30万円稼ぐ教材ビジネス"
            print(f"デフォルトテーマを使用：{theme}")

    run_organization(theme)

    print("\n" + "="*60)
    print("  組織の活動が完了しました 🎉")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
