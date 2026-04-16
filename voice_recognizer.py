import sounddevice as sd
import queue
import json
import sys
from vosk import Model, KaldiRecognizer

class VoiceRecognizer:
    def __init__(self, model_path="/home/masayukitamate/vosk-model-ja-0.22", samplerate=16000, blocksize=8000):
        """
        VoiceRecognizerの初期化関数
        :param model_path: Voskモデルのディレクトリパス
        :param samplerate: サンプリングレート
        :param blocksize: ブロックサイズ
        """
        self.samplerate = samplerate
        self.blocksize = blocksize
        self.q = queue.Queue()
        
        # モデルとレコグナイザーの初期化
        self.model = Model(model_path)
        self.rec = KaldiRecognizer(self.model, self.samplerate)

    def _callback(self, indata, frames, time, status):
        """マイクからの音声データをキューに入れるコールバック関数"""
        if status:
            print(status, file=sys.stderr)
        self.q.put(bytes(indata))

    def listen_generator(self):
        """
        音声を認識し、テキストを逐次返すジェネレーター関数
        """
        with sd.RawInputStream(samplerate=self.samplerate, blocksize=self.blocksize, dtype='int16',
                               channels=1, callback=self._callback):
            print("マイクに入力してください...")
            while True:
                data = self.q.get()
                if self.rec.AcceptWaveform(data):
                    result = json.loads(self.rec.Result())
                    text = result.get("text", "")
                    if text:
                        yield text

    def listen_callback(self, callback_func):
        """
        音声を認識し、コールバック関数にテキストを渡す
        """
        for text in self.listen_generator():
            callback_func(text)
