''' 
poem.txt contains famous poem "Road not taken" by poet Robert Frost. 
You have to read this file in your python program 
nd find out words with maximum occurance.
'''

def find_max_occurance_word(file) :
    with open(file,'r') as f:
        text = f.read()
    # print(text)

    words = text.split(' ')
    # print(words)
    word_count = {}
    for word in words:
        word = word.strip('.,!?";:()').lower()  # Clean punctuation and convert to lowercase
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    max_word = max(word_count, key=word_count.get)
    return max_word, word_count[max_word]  

if __name__ == "__main__":
    file_path = 'poem.txt'
    word, count = find_max_occurance_word(file_path)
    print(f"The word with maximum occurrence is '{word}' which appears {count} times.")

'''
Q2.stocks.csv contains stock price, earnings per share and book value.
 You are writing a stock market application that will process this file 
 and create a new file with financial metrics such as pe ratio 
 and price to book ratio. These are calculated as,
                  pe ratio = price / earnings per share
                price to book ratio = price / book value

'''

def calculate_fiancial_metrics(input, output):
    with open(input, 'r') as infile, open(output, 'w') as outfile:
        header = infile.readline().strip()
        outfile.write("Price,EarningsPerShare,BookValue,PERatio,PriceToBookRatio\n")
        for line in infile:
            # print(line)
            # print("RAW:", repr(line))
            # parts = line.strip().split(',')
            # print("PARTS:", parts)
            parts = line.strip().split(',')
            if len(parts) != 4:
                continue
            try:
                company,price,eps, bv = parts
                price = float(price)
                eps = float(eps)
                bv = float(bv)

            except ValueError:
                 print(f"Skipping line with non-numeric values: {line}")
                 continue

            pe_ratio = price / eps if eps != 0 else 0
            pb_ratio = price / bv if bv != 0 else 0
            outfile.write(f"{price},{eps},{bv},{pe_ratio},{pb_ratio}\n") 
            print(f"Processed stock with Price: {price}, EPS: {eps}, BV: {bv}, PE Ratio: {pe_ratio}, PB Ratio: {pb_ratio}")     

if __name__ == "__main__":
    input_file = 'stocks.csv'
    output_file = 'financial_metrics.csv'
    calculate_fiancial_metrics(input_file, output_file)