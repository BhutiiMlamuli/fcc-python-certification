class HashTable:
    def __init__(self):
        self.collection = {}
    
    def hash(self, key):
        # Sum the Unicode values of each character in the key
        hash_value = 0
        for char in key:
            hash_value += ord(char)
        return hash_value
    
    def add(self, key, value):
        # Compute the hash of the key
        hash_key = self.hash(key)
        
        # If the hash key doesn't exist, create a new dictionary
        if hash_key not in self.collection:
            self.collection[hash_key] = {}
        
        # Add the key-value pair to the nested dictionary
        self.collection[hash_key][key] = value
    
    def remove(self, key):
        # Compute the hash of the key
        hash_key = self.hash(key)
        
        # Check if the hash key exists in collection
        if hash_key in self.collection:
            # Check if the specific key exists in the nested dictionary
            if key in self.collection[hash_key]:
                # Remove the key-value pair
                del self.collection[hash_key][key]
                
                # If the nested dictionary is now empty, remove the hash key
                if not self.collection[hash_key]:
                    del self.collection[hash_key]
    
    def lookup(self, key):
        # Compute the hash of the key
        hash_key = self.hash(key)
        
        # Check if the hash key exists in collection
        if hash_key in self.collection:
            # Check if the specific key exists in the nested dictionary
            if key in self.collection[hash_key]:
                return self.collection[hash_key][key]
        
        # Key not found, return None
        return None


# Test the implementation
if __name__ == "__main__":
    # Test basic functionality
    ht = HashTable()
    
    # Test hash method
    print(f"Hash of 'golf': {ht.hash('golf')}")  # Should be 424
    
    # Test add and lookup
    ht.add('golf', 'sport')
    print(f"Collection after adding 'golf': {ht.collection}")
    print(f"Lookup 'golf': {ht.lookup('golf')}")  # Should return 'sport'
    
    # Test multiple keys with same hash
    ht2 = HashTable()
    ht2.add('dear', 'friend')
    ht2.add('read', 'book')
    print(f"Collection with dear and read: {ht2.collection}")
    
    # Test remove
    ht3 = HashTable()
    ht3.add('golf', 'sport')
    print(f"Before remove: {ht3.collection}")
    ht3.remove('golf')
    print(f"After remove: {ht3.collection}")
    
    # Test remove non-existent key
    ht4 = HashTable()
    ht4.add('golf', 'sport')
    ht4.remove('tennis')  # Should not raise an error
    
    # Test lookup for non-existent key
    print(f"Lookup non-existent key: {ht.lookup('tennis')}")  # Should return None
    
    # Test adding keys with same hash
    ht5 = HashTable()
    ht5.add('fcc', 'coding')
    ht5.add('cfc', 'chemical')
    print(f"Collection with fcc and cfc: {ht5.collection}")
    
    # Test remove only specific key when multiple keys share hash
    ht6 = HashTable()
    ht6.add('dear', 'friend')
    ht6.add('read', 'book')
    print(f"Before removing 'dear': {ht6.collection}")
    ht6.remove('dear')
    print(f"After removing 'dear': {ht6.collection}")
    
    # Expected outputs
    print("\n--- Expected outputs ---")
    print("Hash of 'golf': 424")
    print("Lookup 'golf': sport")
    print("Collection with dear and read: {412: {'dear': 'friend', 'read': 'book'}}")
    print("Collection with fcc and cfc: {300: {'fcc': 'coding', 'cfc': 'chemical'}}")