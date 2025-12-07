# read data from file
def read_file(filename : str):
    data = []
    with open(filename, "r", encoding="UTF-8") as file:
        data = [x.strip().split(";") for x in file.readlines()]
    
    
    return data

# transform data to proper data types and add third column
# ratio (value/weight)
def transform_data(data : list):
    for i in range(len(data)):
       data[i][1] = int(data[i][1])
       data[i][2] = int(data[i][2])
       data[i].append(round(data[i][1] / data[i][2], 2))
    
    return data

# criterion expense (starting with most expensive item)
def pack_backpack_1(data : list, capacity : int):
   fill = 0
   pack_items = []
   pack_value = 0
   data = sorted(data, key= lambda x : x[1], reverse=True)
   while fill < capacity:
       rest = capacity - fill
       suitable = [x for x in data if x[2] <= rest]
       if len(suitable) == 0:
           break
       suitable = suitable[0]
       pack_items.append(suitable[0])
       pack_value += suitable[1]
       fill += suitable[2]
    
   return pack_value, pack_items

# criterion weight (starting with lightest item)
def pack_backpack_2(data : list, capacity : int):
   fill = 0
   pack_items = []
   pack_value = 0
   data = sorted(data, key= lambda x : x[2])
   while fill < capacity:
       rest = capacity - fill
       suitable = [x for x in data if x[2] <= rest]
       if len(suitable) == 0:
           break
       suitable = suitable[0]
       pack_items.append(suitable[0])
       pack_value += suitable[1]
       fill += suitable[2]
    
   return pack_value, pack_items

# criterion ratio value/weight (starting with biggest)
def pack_backpack_3(data : list, capacity : int):
   fill = 0
   pack_items = []
   pack_value = 0
   data = sorted(data, key= lambda x : x[3], reverse=True)
   while fill < capacity:
       rest = capacity - fill
       suitable = [x for x in data if x[2] <= rest]
       if len(suitable) == 0:
           break
       suitable = suitable[0]
       pack_items.append(suitable[0])
       pack_value += suitable[1]
       fill += suitable[2]
    
   return pack_value, pack_items

def compare_methods(filename : str, backpack_capacity : int):
    file_data = transform_data(read_file("data.txt"))

    answ_1 = pack_backpack_1(file_data, backpack_capacity)
    answ_2 = pack_backpack_2(file_data, backpack_capacity)
    answ_3 = pack_backpack_3(file_data, backpack_capacity)

    print("Method 1 - Starting with the most expensive item")
    print(f"Packed items : {answ_1[1]}")
    print(f"Value of packed items : {answ_1[0]}\n")

    print("Method 2 - Starting with the lightest item")
    print(f"Packed items : {answ_2[1]}")
    print(f"Value of packed items : {answ_2[0]}\n")
    
    print("Method 3 - Starting with item with the highest ratio")
    print(f"Packed items : {answ_3[1]}")
    print(f"Value of packed items : {answ_3[0]}\n")

    
    
if __name__ == "__main__":
    compare_methods("data.txt", 10)