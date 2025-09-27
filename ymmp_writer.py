import json

# キャラクターごとの固定設定
character_settings = {
    "【仮キャラ】": {
        "Color": {"A": 255.0, "R": 255.0, "G": 255.0, "B": 255.0}, 
        "Position": {"X": 450.0, "Y": 450.0},
        "CharacterName": "仮キャラ"
    },
    "ナレーション": {
        "Color": {"A": 255.0, "R": 224.0, "G": 224.0, "B": 224.0},
        "Position": {"X": 450.0, "Y": 650.0},
        "CharacterName": "ナレーション"
    },
    "PL1": {
        "Color": {"A": 255.0, "R": 255.0, "G": 0.0, "B": 0.0},
        "Position": {"X": 250.0, "Y": 800.0},
        "CharacterName": "PL1"
    },
    "PL2": {
        "Color": {"A": 255.0, "R": 0.0, "G": 255.0, "B": 0.0},
        "Position": {"X": 650.0, "Y": 800.0},
        "CharacterName": "PL2"
    },
    "PL3": {
        "Color": {"A": 255.0, "R": 0.0, "G": 0.0, "B": 255.0},
        "Position": {"X": 850.0, "Y": 800.0},
        "CharacterName": "PL3"
    },
    "PL4": {
        "Color": {"A": 255.0, "R": 255.0, "G": 255.0, "B": 0.0},
        "Position": {"X": 50.0, "Y": 800.0},
        "CharacterName": "PL4"
    }
}

# 感情の強弱に応じた演出設定
effect_settings = {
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

def write_ymmp(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        adjusted_data = json.load(f)

    items = []
    current_time = 0
    
    # YMMの秒→フレーム換算
    seconds_per_frame = 60
    
    # タイムラインの初期化
    if not adjusted_data:
        print("データが空です。処理をスキップします。")
        return

    # 全アイテムを処理
    for i, entry in enumerate(adjusted_data):
        char_name = entry.get("character")
        
        # 演出設定を取得
        strength = entry.get("strength", "normal")
        effect_props = effect_settings.get(strength, effect_settings["normal"])
        
        # キャラクターごとの固定設定を取得
        settings = character_settings.get(char_name, character_settings["【仮キャラ】"])
        
        # セリフの長さ（文字数に応じて動的に計算）
        length = len(entry["dialogue"]) * 30.0
        
        # セリフ間の空白時間
        # ここでは adjust_data.py のロジックを再利用
        pause_time = 0.0
        if strength == "weak":
            pause_time = 0.5
        elif strength == "normal":
            pause_time = 0.3
        elif strength == "strong":
            pause_time = 0.1
        elif strength == "max":
            pause_time = 0.0

        items.append({
            "$type": "YukkuriMovieMaker.Project.Items.VoiceItem, YukkuriMovieMaker",
            "Serif": entry["dialogue"],
            "CharacterName": settings["CharacterName"],
            "Layer": 0,
            "Start": current_time,
            "Length": length,
            "Hatsuon": "はつおん/は/ここ",
            "VoiceParameter": {
                "Volume": {
                    "Values": [{"Value": effect_props["Volume"]}],
                    "AnimationType": "なし"
                },
                "Speed": {
                    "Values": [{"Value": 100.0}],
                    "AnimationType": "なし"
                }
            },
            "Decorations": [effect_props["Effect"]] if "Effect" in effect_props else [],
            "IsHiddenWhenNoSpeech": False,
            "IsLocked": False,
            "IsSkipped": False,
            "IsHidden": False,
            "Font": "MS ゴシック",
            "FontSize": {
                "Values": [{"Value": effect_props["FontSize"]}],
                "AnimationType": "なし"
            },
            "FontColor": {
                "Values": [{"Value": settings["Color"]["R"]}, {"Value": settings["Color"]["G"]}, {"Value": settings["Color"]["B"]}, {"Value": settings["Color"]["A"]}],
                "AnimationType": "なし"
            },
            "Outline": True,
            "Position": {
                "Values": [{"Value": settings["Position"]["X"]}, {"Value": settings["Position"]["Y"]}],
                "AnimationType": "なし"
            },
            "FontBold": effect_props["FontSize"] > 120.0
        })
        
        current_time += length + (pause_time * seconds_per_frame)

    project = {
        "FilePath": output_file,
        "Timeline": {
            "VideoInfo": {
                "FPS": 60,
                "Hz": 48000,
                "Width": 1920,
                "Height": 1080
            },
            "Items": items,
            "Tracks": []
        }
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(project, f, indent=4, ensure_ascii=False)

    print(f"YMMプロジェクト出力完了！: {output_file}")


# 実行例
write_ymmp("adjusted_data.json", "auto_project.ymmp")