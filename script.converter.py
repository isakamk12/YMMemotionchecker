import re

# 変換された台本ファイルを読み込む
with open('sample_script.txt', 'r', encoding='utf-8') as f:
    script_lines = f.readlines()

parsed_data = []

# 各行を解析
for line in script_lines:
    if not line.strip():
        continue
    
    # キャラ名 + 「台詞」 を抽出
    match = re.search(r'^(.*?)「(.*?)」', line)
    
    if match:
        character = match.group(1).strip()
        dialogue = match.group(2).strip()
        
        # 感情タグと強弱を抽出
        tag_match = re.search(r'(\(.*?\)|\[.*?\]|\{.*?\}|《.*?》)', dialogue)
        
        emotion_tag = None
        strength = None
        cleaned_dialogue = dialogue
        
        if tag_match:
            full_tag = tag_match.group(1)
            if full_tag.startswith('('):
                strength = "weak"
            elif full_tag.startswith('['):
                strength = "normal"
            elif full_tag.startswith('{'):
                strength = "strong"
            elif full_tag.startswith('《'):
                strength = "max"
            
            emotion_tag = re.sub(r'[()\[\]{}《》]', '', full_tag)
            cleaned_dialogue = dialogue.replace(full_tag, '').strip()

        parsed_data.append({
            "character": character,
            "dialogue": cleaned_dialogue,
            "emotion_tag": emotion_tag,
            "strength": strength
        })

# 出力確認
for item in parsed_data:
    print(f"キャラ: {item['character']}, セリフ: {item['dialogue']}, 感情タグ: {item['emotion_tag']}, 強弱: {item['strength']}")
