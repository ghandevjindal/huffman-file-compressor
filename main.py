from huffman import HuffmanCoding

if __name__ == "__main__":
    path = input("Enter file path: ")
    
    h = HuffmanCoding(path)
    output_path = h.compress()
    h.decompress(output_path)

    print("Compression & Decompression Done ✅")