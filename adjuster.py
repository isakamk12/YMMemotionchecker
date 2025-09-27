import json

# 強弱に応じた調整パラメータの辞書
adjustment_settings = {
    "weak": {
        "FontSize": 100.0,
        "Volume": -10.0,
        "Effect": {"$type": "YukkuriMovieMaker.Project.Effects.InOutTextEffect, YukkuriMovieMaker.Effects", "InTime": 0.1, "OutTime": 0.1, "AnimationType": "フェード"}
    },
    "normal": {
        "FontSize": 120.0,
        "Volume": 0.0,
        "Effect": {"$type": "YukkuriMovieMaker.Project.Effects.InOutTextEffect, YukkuriMovieMaker.Effects", "InTime": 0.0, "OutTime": 0.0, "AnimationType": "なし"}
    },
    "strong": {
        "FontSize": 150.0,
        "Volume": 10.0,
        "Effect": {"$type": "YukkuriMovieMaker.Project.Effects.TextEffect, YukkuriMovieMaker.Effects", "AnimationType": "バウンド", "Values": [{"Value": 1.1}]}
    },
    "max": {
        "FontSize": 200.0,
        "Volume": 20.0,
        "Effect": {"$type": "YukkuriMovieMaker.Project.Effects.ShakeEffect, YukkuriMovieMaker.Effects", "ShakeType": "テキスト", "Strength": 10.0}
    }
}

def adjust_data(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        parsed_data = json.load(f)
    
    adjusted_data = []
    
    for item in parsed_data:
        strength = item.get("strength", "normal")
        settings = adjustment_settings.get(strength, adjustment_settings["normal"])
        
        # 新しいキー名でパラメータを追加
        item["FontSize"] = settings["FontSize"]
        item["Volume"] = settings["Volume"]
        item["Effect"] = settings["Effect"]
        
        adjusted_data.append(item)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(adjusted_data, f, indent=4, ensure_ascii=False)
        
    print(f"調整完了！'{output_file}'に出力しました。")

# 実行例
adjust_data("parsed_data.json", "adjusted_data.json")