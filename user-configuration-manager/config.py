test_settings = {}

def add_setting(settings, key_value_tuple):
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, key_value_tuple):
    key, value = key_value_tuple
    key = key.lower()
    value = value.lower()
    
    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    key = key.lower()
    
    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    
    result = "Current User Settings:\n"
    for key, value in settings.items():
        # Capitalize the first letter of the key
        capitalized_key = key.capitalize()
        result += f"{capitalized_key}: {value}\n"
    
    return result

# Test the functions
if __name__ == "__main__":
    # Test adding settings
    print(add_setting(test_settings, ('theme', 'dark')))
    print(add_setting(test_settings, ('language', 'english')))
    print(add_setting(test_settings, ('notifications', 'enabled')))
    
    # Test adding existing setting
    print(add_setting(test_settings, ('THEME', 'light')))
    
    # Test updating settings
    print(update_setting(test_settings, ('theme', 'light')))
    print(update_setting(test_settings, ('volume', 'high')))
    
    # Test deleting settings
    print(delete_setting(test_settings, 'language'))
    print(delete_setting(test_settings, 'volume'))
    
    # Test viewing settings
    print(view_settings(test_settings))
    
    # Test viewing empty settings
    empty_settings = {}
    print(view_settings(empty_settings))