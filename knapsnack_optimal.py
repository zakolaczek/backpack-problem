# read data from file
def read_file(filename : str):
    data = []
    with open(filename, "r", encoding="UTF-8") as file:
        data = [x.strip().split(";") for x in file.readlines()]
    
    
    return data

def transform_data(data : list):
    items = [x[0] for x in data]
    values = [int(x[1]) for x in data]
    weights = [int(x[2]) for x in data]

    return items, values, weights


def greedy_general_knapsack(backpack_capacity, items, values, weights):
    answer_values = []
    answer_indexes = []

    current_items = []
    for i in range(len(items)):
        current_pack_values = []
        current_pack_indexes = []
        current_items.append((items[i], values[i], weights[i]))
        for j in range(backpack_capacity):
            current_capacity = j + 1
            fill = 0
            value = 0
            index = 0
            while fill < current_capacity:
                rest = current_capacity - fill
                suitable = [x for x in current_items if x[2] <= rest]
                if len(suitable) == 0:
                    break
                else:
                    suitable = sorted(suitable, key=lambda x: x[1], reverse=True)
                    fill += suitable[0][2]
                    value += suitable[0][1]
                    
                    name = suitable[0][0]
                    index = items.index(name) + 1
        
            current_pack_values.append(value)
            current_pack_indexes.append(index)
        
        answer_values.append(current_pack_values)
        answer_indexes.append(current_pack_indexes)
    
    print("TABLE Pij")
    for elem in answer_values:
        print(elem)


    print("\n\nTABLE Qij")
    for elem in answer_indexes:
        print(elem)
    
    print(f"\n\nThe highest value possible : {answer_values[-1][-1]}")

    items_packed = []
    last_line = answer_indexes[-1]
    
    current_index = 9
    while current_index > 0:
        read = last_line[current_index]
        items_packed.append(items[read - 1])
        current_index -= weights[read - 1]
    
    items_packed_s = " , ".join(items_packed)
    print(f"Items we packed : {items_packed_s}")

            
if __name__ == "__main__":
    f_items, f_values, f_weights = transform_data(read_file("data.txt"))
    greedy_general_knapsack(10, f_items, f_values, f_weights )