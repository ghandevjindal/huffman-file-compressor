# 🗜️ Huffman File Compressor

A Python-based file compression and decompression tool using **Huffman Coding**, a lossless data compression algorithm.

---

## 🚀 Features

* Compress text files into binary format
* Decompress files back to original text
* Efficient frequency-based encoding
* Uses Min Heap for optimal performance

---

## 🧠 How It Works

1. Count frequency of each character
2. Build a Min Heap
3. Construct Huffman Tree
4. Generate binary codes
5. Encode text
6. Save compressed binary file

---

## 📦 Project Structure

```
huffman-file-compressor/
│
├── huffman.py        # Core logic
├── main.py           # Entry point
├── sample.txt        # Example file
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/huffman-file-compressor.git
cd huffman-file-compressor
```

---

## ▶️ Usage

```bash
python main.py
```

Enter file path when prompted.

---

## 📊 Example

Input:

```
hello world
```

Compressed → `hello.bin`
Decompressed → `hello_decompressed.txt`

---

## 🛠 Tech Used

* Python
* Heap (heapq)
* Binary Trees

---

## 💡 Future Improvements

* CLI arguments support
* GUI version
* Support for large files
* File metadata storage

---

## 👨‍💻 Author

Ghandev Jindal
