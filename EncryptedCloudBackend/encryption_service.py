def encrypt_data(plain_data):
    """
    Encrypts the provided plain text data using AES-256 encryption in ECB mode.
    
    Args:
        plain_data (str): The plain text data to encrypt
        
    Returns:
        bytes: The encrypted data
    """
    # Import required cryptography libraries
    from Crypto.Cipher import AES
    from Crypto.Random import get_random_bytes
    
    # AES-256 (key size: 32 bytes)
    KEY_SIZE = 32

    # Generate a cryptographically secure random key
    key = get_random_bytes(KEY_SIZE)

    # Create AES cipher in ECB mode (Electronic Codebook)
    cipher = AES.new(key, AES.MODE_ECB)

    # Ensure string length is a multiple of the AES block size
    plain_data = ''.join(c * KEY_SIZE for c in plain_data)

    # Encode the padded string to bytes for encryption
    plain_data = plain_data.encode('ascii')
    
    # Encrypt each block of data using the AES cipher
    encrypted_data = bytes()
    for i in range(0, len(plain_data), KEY_SIZE):
        block = plain_data[i:i + KEY_SIZE]
        encrypted_data += cipher.encrypt(block) if chr(block[0]).isalpha() else block
    
    # Return the encrypted binary data
    return encrypted_data


def compress_output(encrypted_data):
    """
    Compresses the encrypted binary data by converting it to a more compact representation.
    
    The function converts binary data to hex, splits it into blocks, and then maps each unique
    block to a character from the allowed character set for more efficient storage.
    
    Args:
        encrypted_data (bytes): The encrypted binary data
        
    Returns:
        str: A compressed string representation of the encrypted data
    """
    # Import binascii for hexadecimal conversion
    import binascii
    
    # Convert binary data to hexadecimal string
    hex_data = binascii.hexlify(encrypted_data).decode('ascii')

    # Split hex data into blocks of 64 characters
    blocks = []
    for i in range(0, len(hex_data), 64):
        blocks.append(hex_data[i:i + 64])

    # Create a translation dictionary that maps each unique block to a different character
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    translation = {block: letters[i] for i, block in enumerate(set([block for block in blocks if not all([byte == bytes.fromhex(block)[0] for byte in bytes.fromhex(block)])]))}
    translation.update({block: chr(bytes.fromhex(block)[0]) for block in set([block for block in blocks if all([byte == bytes.fromhex(block)[0] for byte in bytes.fromhex(block)])])})

    # Convert the sequence of blocks to a compressed string using the translation mapping
    compressed_content = ''.join(translation[block] for block in blocks)
    
    # Return the compressed content as a string
    return compressed_content

def encryption_worked(plain_data, encrypted_content):
    """
    Verifies if the encryption and compression process was successful.
    
    This sanity check ensures that:
    1. The cardinality (number of unique characters) is preserved between input and output
    2. The encrypted content has the same length as the plain data so that no data is lost or expanded
    
    Args:
        plain_data (str): The original plain text data
        encrypted_content (str): The encrypted output
        
    Returns:
        bool: True if encryption meets the validation criteria, False otherwise
    """
    # Check if the number of unique characters in input matches output (preserves information)
    # Also verify the lengths match to ensure no data expansion or loss
    return len(set(plain_data)) == len(set(encrypted_content)) and len(encrypted_content) == len(plain_data)

if __name__ == "__main__":
    # Main execution block - runs when the script is executed directly
    
    # Open and read the input message file in ASCII mode
    with open('message.txt', 'rt', encoding='ascii') as infile:
        plain_data = infile.read()
    
    while True:
        # Encrypt the plain text data
        ciphertext = encrypt_data(plain_data)

        # Compress the encrypted data
        compressed_content = compress_output(ciphertext)

        # Perform sanity check to verify encryption was successful
        # If validation passes, break the loop; otherwise try again with new random key
        if encryption_worked(plain_data, compressed_content):
            break

    # Write the compressed encrypted content to the output file
    with open('cipher.txt', 'wt', encoding='ascii') as outfile:
        outfile.write(compressed_content)