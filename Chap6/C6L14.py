# Assignment
# In Fantasy Quest, we store each server's disk size as a binary string. It's in bytes, but we need it in bits.
# Complete get_server_size_in_bits. Convert binary_string to an integer to get the number of bytes. There are 8 bits in a byte, so multiply by 8 and return the result.
# For example, get_server_size_in_bits("110") should return 48 because "110" represents 6 bytes, and 6 * 8 = 48.

def get_server_size_in_bits(binary_string):
    return int(binary_string,2) * 8