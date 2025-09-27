import re

# 感情とキーワードの辞書
emotion_keywords = {
    "angry": ["ふざけんな", "黙ってろ", "バカな", "うるさい", "なげる", "撃つ", "切る"],
    "surprise": ["まさか", "なんだって", "え？", "嘘だ", "ありえない"],
    "sad": ["ごめん", "辛い", "悲しい", "無理だ", "はぁ"],
    "joy": ["やった", "嬉しい", "最高", "よし"],
    "serious": ["真剣", "裁く", "祈れ", "無情"],
    "calm": ["そう", "はい", "ああ", "うむ", "では"],
    "action": ["タックル", "銃撃", "切る", "投げる"]
}

# 強弱ごとに括弧の種類を割り当て
def make_tag(emotion, dialogue):
    # 強弱を決定 (感嘆符や句読点から判断する簡易ロジック)
    strength = "normal"
    if "！" in dialogue or "？" in dialogue:
        strength = "strong"
    elif "…" in dialogue or "、" in dialogue:
        strength = "weak"
    
    if strength == "weak":
        return f"({emotion})"
    elif strength == "normal":
        return f"[{emotion}]"
    elif strength == "strong":
        return f"{{{emotion}}}"
    return f"[{emotion}]"

def add_tags(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        if not line.strip():
            continue

        # キャラ名とセリフ抽出
        match = re.search(r'^(.*?)「(.*?)」', line)
        if not match:
            continue

        character = match.group(1).strip()
        dialogue = match.group(2).strip()

        # 感情を決定
        emotion = "calm"
        for tag, keywords in emotion_keywords.items():
            for keyword in keywords:
                if keyword in dialogue:
                    emotion = tag
                    break
            if emotion != "calm":
                break
        
        # タグと強弱を挿入
        tag = make_tag(emotion, dialogue)
        new_line = f"{character}「{tag} {dialogue}」"
        new_lines.append(new_line)

    # タグ付けされた台本を出力
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(new_lines))

    print("タグ付け完了:", output_file)

# 実行例
add_tags("script_no_tags.txt", "script_with_tags.txt")