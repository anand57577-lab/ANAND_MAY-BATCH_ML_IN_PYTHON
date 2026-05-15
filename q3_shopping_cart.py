# PART A: Spot the Bug


def add_item(item, cart=[]):
    cart.append(item)
    return cart

print("PART A OUTPUT:")
print(add_item("apple"))               # ['apple']
print(add_item("banana"))              # ['apple', 'banana']
print(add_item("milk", cart=['bread'])) # ['bread', 'milk']
print(add_item("eggs"))                # ['apple', 'banana', 'eggs']


# Explanation:
# cart=[] is created only ONCE when function is defined.
# So repeated calls without passing cart use SAME list.
# "milk" uses a new custom cart, so it does not affect default cart.


  
# PART B: Fix It
  

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []   # Fresh new list every call
    cart.append(item)
    return cart


print("\nPART B OUTPUT:")
print(add_item_fixed("apple"))   # ['apple']
print(add_item_fixed("banana"))  # ['banana']
print(add_item_fixed("eggs"))    # ['eggs']



# PART C: Build the Cart System

# 1. Create cart
def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


# 2. Add item to cart
def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


# 3. Attempt tuple update
def update_price(price_tuple, new_price):
   
    try:
        # Attempting to change first element of tuple
        price_tuple[0] = new_price

    except TypeError as e:
        print("Error:", e)

    # Tuples are immutable
    # price_tuple[0] = new_price  
    # This raises TypeError


# 4. Calculate total
def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    # Apply discount
    final_total = total - (total * cart["discount"] / 100)

    return final_total



# DEMO FOR TWO CUSTOMERS

cart1 = create_cart("Anand", 10)
cart2 = create_cart("Aarav", 20)

# Add items for cart1
add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 1000, 2)

# Add items for cart2
add_to_cart(cart2, "Phone", 30000, 1)
add_to_cart(cart2, "Charger", 1500, 1)


# Display carts
print("\nPART C OUTPUT:")

print("\nCart 1:")
print(cart1)

print("Total after discount:", calculate_total(cart1))

print("\nCart 2:")
print(cart2)

print("Total after discount:", calculate_total(cart2))



# Tuple Immutability Demo


price_data = (50000,)

try:
    price_data[0] = 60000
except TypeError as e:
    print("\nTuple Error:", e)


# ==========================================
# DISCUSSION POINTS
# ==========================================

# 1. Why is discount=0 safe but cart=[] dangerous?
# discount=0 is immutable (int), so it cannot be unexpectedly changed.
# cart=[] is mutable (list), so changes persist across function calls.

# 2. Rebinding vs Mutating:
# Rebinding = variable points to new object
# Mutating = changing same object internally

# 3. Mutable Types:
# list, dict, set

# Immutable Types:
# int, float, str, tuple

# 4. Passing list into function:
# Yes, external list changes if mutated because lists are passed by reference.