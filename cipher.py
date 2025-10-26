_internal_const = [50, 52, 53, 56, 54, 57, 48, 48]
processing_values = [int(chr(c)) for c in _internal_const]

def _process_text(text, mode):
    ord_values = [ord(c) for c in text]
    
    num_iterations = len(processing_values)
    pipe = len(processing_values)
    
    PRINTABLE_START = 33
    PRINTABLE_END = 126
    PRINTABLE_RANGE = PRINTABLE_END - PRINTABLE_START + 1

    for i in range(num_iterations):
        next_ord_values = []
        
        if mode == 'encode':
            sign = (-1) ** i
        else:
            sign = (-1) ** i
            
        for j in range(len(ord_values)):
            current_ord = ord_values[j]
            current_char = chr(current_ord)
            
            if current_char.isspace():
                next_ord_values.append(current_ord)
                continue

            if mode == 'encode':
                key_index = (j + i) % pipe
            else:
                key_index = (j + (pipe - 1) - i) % pipe
                
            shift_value = processing_values[key_index] * sign
            
            if not (PRINTABLE_START <= current_ord <= PRINTABLE_END):
                next_ord_values.append(current_ord)
                continue
                
            normalized_ord = current_ord - PRINTABLE_START
            shifted_normalized = (normalized_ord + shift_value) % PRINTABLE_RANGE
            new_ord = shifted_normalized + PRINTABLE_START
            
            next_ord_values.append(new_ord)
            
        ord_values = next_ord_values

    return "".join([chr(o) for o in ord_values])

def encode(text):
    return _process_text(text, 'encode')

def decode(text):
    return _process_text(text, 'decode')

def main():
    print("--- Text Encoder/Decoder ---")
    
    while True:
        print("\nWhat would you like to do?")
        choice = input("1: Encode\n2: Decode\n3: Exit\nEnter choice (1, 2, or 3): ").strip()
        
        if choice == '1':
            text = input("Enter text to encode: ")
            encoded_text = encode(text)
            print(f"Encoded text: {encoded_text}")
            
        elif choice == '2':
            text = input("Enter text to decode: ")
            decoded_text = decode(text)
            print(f"Decoded text: {decoded_text}")
            
        elif choice == '3':
            print("Exiting.")
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()

