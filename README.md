# 🤖 Claude AI仮想組織システム

> **ClaudeのAPIを使って、営業・マーケ・制作・GMの4チームからなるAI組織を構築するPythonスクリプト**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Anthropic](https://img.shields.io/badge/Claude-claude--sonnet--4--6-purple.svg)](https://anthropic.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 概要

テーマを1行入力するだけで、4つのAIエージェントが役割に応じた戦略提案を行い、
GMが統合レポートをtxtファイルに自動保存します。

```
あなた：テーマ入力（例：「AI教材ビジネスで30万円稼ぐ戦略」）
   ↓
💼 営業チーム  → 販売戦略・価格設計・月次売上計画
📣 マーケチーム → キャッチコピー・SNS戦略・集客ファネル
🎨 制作チーム  → 教材構成・制作スケジュール・差別化戦略
   ↓
🏆 GM統合      → 全提案を統合した実行ロードマップ
   ↓
📄 report_YYYYMMDD.txt に自動保存
```

---

## ⚡ クイックスタート

### 1. リポジトリをクローン

```bash
git clone https://github.com/あなたのID/claude-ai-organization.git
cd claude-ai-organization
```

### 2. 依存関係をインストール

```bash
pip install -r requirements.txt
```

### 3. APIキーを設定

```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-xxxxxxxx

# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-xxxxxxxx
```

### 4. 実行

```bash
python organization.py
```

または、テーマを直接指定：

```bash
python organization.py "副業で月30万円稼ぐAI活用術"
```

---

## 📁 ファイル構成

```
claude-ai-organization/
├── organization.py      # メインプログラム
├── requirements.txt     # 依存関係
├── README.md            # このファイル
├── examples/
│   ├── report_sample.txt    # サンプルレポート
│   └── custom_agents.py     # カスタムエージェント例
└── reports/             # 生成レポートの保存先（自動作成）
```

---

## 🤖 エージェント詳細

### 💼 営業チーム
- ターゲット顧客分析
- ラダー型価格設計（無料〜高単価）
- 月次売上計画（30万円達成ロードマップ）
- 販売チャネル戦略

### 📣 マーケティングチーム
- ブランドコンセプト・キャッチコピー
- SNS投稿カレンダー設計
- コンテンツファネル構築
- 集客KPI設定

### 🎨 制作チーム
- 教材・コンテンツ構成設計
- 制作スケジュール
- 差別化ポイント定義
- 品質基準設定

### 🏆 GM（ゼネラルマネジャー）
- 3チームの提案を統合
- 優先順位付きアクションプラン
- リスクと対策
- KPI・成功指標

---

## 🛠️ カスタマイズ方法

### エージェントを追加する

```python
AGENTS["finance"] = {
    "name": "財務チーム",
    "emoji": "💰",
    "system": """あなたはAI組織の財務チームリーダーです。
役割：収支計画・資金調達・ROI最大化の専門家
..."""
}
```

### モデルを変更する

```python
# organization.py の model パラメータを変更
model="claude-opus-4-6"   # より高精度
model="claude-haiku-4-5-20251001"  # より高速・低コスト
```

---

## 💡 活用例

```bash
# 教材ビジネス
python organization.py "ClaudeでAI組織を作って30万円稼ぐ教材ビジネス"

# YouTube戦略
python organization.py "AIチャンネルで月100万再生を達成する戦略"

# SaaS立ち上げ
python organization.py "AI文章生成SaaSを3ヶ月でリリースする計画"

# 副業戦略
python organization.py "会社員が週末だけで月10万円稼ぐ副業戦略"
```

---

## 📊 コスト目安

| モデル | 1回の実行コスト |
|--------|----------------|
| claude-sonnet-4-6 | 約15〜45円 |
| claude-opus-4-6 | 約75〜150円 |
| claude-haiku-4-5 | 約3〜10円 |

---

## 📄 ライセンス

MIT License - 自由に使用・改変・商用利用可能

---

## 🙏 作者

**AI組織構築専門家**
- X（Twitter）：@ai_soshiki_pro
- note：AI組織構築の実況記録を毎日更新中

---

⭐ **このリポジトリが役に立ったらStarをお願いします！**
