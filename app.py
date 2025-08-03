from flask import Flask, jsonify, request
from flask_cors import CORS
import csv
import math

app = Flask(__name__)
CORS(app)

words = {}
selected_words = set()

@app.route('/api/words')
def get_words():
    words = []
    with open('vocabulary.csv', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # 只取英文、中文、等級
            words.append({
                'english': row['english'],
                'chinese': row['chinese'],
                'level': row['level'] #print(str(int(math.floor(float(row['level'].replace('S',''))))))
            })
    return jsonify(words)

@app.route('/api/get_selected_words', methods=['POST'])
def get_selected_words():
    with open('selected_words.txt', 'r', encoding='utf-8') as f:
        words = f.readlines()
    return jsonify(words)

@app.route('/api/save_selected_word', methods=['POST'])
def save_selected_word():
    data = request.get_json()
    word = data.get('word')
    if word:
        with open('selected_words.txt', 'a', encoding='utf-8') as f:
            f.write(word + '\n')
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'No word provided'}), 400

@app.route('/api/delete_selected_word', methods=['POST'])
def delete_selected_word():
    data = request.get_json()
    word = data.get('word')
    if word:
        # 讀取所有單字
        with open('selected_words.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        # 移除目標單字（去除換行符）
        lines = [line for line in lines if line.strip() != word]
        # 寫回檔案
        with open('selected_words.txt', 'w', encoding='utf-8') as f:
            f.writelines(lines)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'No word provided'}), 400

if __name__ == '__main__':
    app.run(debug=True)
