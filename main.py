from voice_recognizer import VoiceRecognizer

def main():
    # インスタンスの作成 (モデルのパスを必要に応じて指定)
    recognizer = VoiceRecognizer(model_path="/home/masayukitamate/vosk-model-ja-0.22")
    
    # 認識されたテキストをジェネレータとして処理
    for text in recognizer.listen_generator():
        print(text)

if __name__ == "__main__":
    main()