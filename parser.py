import re
import json

# `tagger.py`が作成したタグ付き台本を読み込み、解析結果をJSONファイルとして出力
def parse_and_save(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    parsed_data = []
    
    for line in lines:
        if not line.strip():
            continue
        
        # 正規表現を使って情報を抽出
        match = re.search(r'^(.*?)「(《?.*?》?|\[.*?\]|\{.*?\}|\(.*?\))(.*?)」', line)
        
        if match:
            character = match.group(1).strip()
            full_tag = match.group(2).strip()
            cleaned_dialogue = match.group(3).strip()
            
            emotion_tag = None
            strength = None
            
            # パーレンの種類で強弱を判定
            if full_tag.startswith('('):
                strength = "weak"
            elif full_tag.startswith('['):
                strength = "normal"
            elif full_tag.startswith('{'):
                strength = "strong"
            elif full_tag.startswith('《'):
                strength = "max"
            
            # 感情タグ（例: "happy"）を抽出
            emotion_tag = re.sub(r'[\(\)\[\]\{\}《》]', '', full_tag)

            parsed_data.append({
                "character": character,
                "dialogue": cleaned_dialogue,
                "emotion_tag": emotion_tag,
                "strength": strength
            })

    # 解析結果をJSONファイルとして書き出す
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(parsed_data, f, indent=4, ensure_ascii=False)
        
    print(f"解析完了！'{output_file}'に出力しました。")


# 実行例
parse_and_save("script_with_tags.txt", "parsed_data.json")