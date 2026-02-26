import locale
locale.setlocale(locale.LC_ALL, 'tr_TR.UTF-8')

def read_neighborhoods_file():
    neighborhoods_data = []
    try:
        with open("neighborhoods.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("->")
                if len(parts) == 3:
                    neighborhoods_and_province, district, town = parts
                elif len(parts) == 2:
                    neighborhoods_and_province, town = parts
                    district = None
                else:
                    continue
                neighborhoods, province = neighborhoods_and_province.split(" ", 1)
                neighborhoods_data.append((neighborhoods, province, district, town))
    except FileNotFoundError:
        print("There is no such file!")
    return neighborhoods_data

def search_exact_match(neighborhoods_data,search_name):
    results = []
    for neighborhoods,province,district,town in neighborhoods_data:
        if neighborhoods.upper() == search_name.upper():
            results.append((neighborhoods,province,district,town))
    return results

def search_partial_match(neighborhoods_data,search_name):
    results =[]
    for neighborhoods,province,district,town in neighborhoods_data:
        if search_name.upper() in neighborhoods.upper() :
            results.append((neighborhoods,province,district,town))
    return results

def list_by_province(neighborhoods_data,province_name):
    results=[]
    order = input("Enter Ascending(a) or Descending(d):").strip().lower()
    province_name = province_name.replace('i','İ')
    for neighborhoods,province,district,town in neighborhoods_data:
        if province_name.upper().strip() == province.upper().strip():
            results.append((neighborhoods,province,district,town))
    
    if not results:
        print(" There is no match found.")       
    if order == 'a':
        results.sort(key=lambda x: locale.strxfrm(x[0]))
    elif order =='d':
        results.sort(key=lambda x:locale.strxfrm(x[0]),reverse=True)
    else:
        print('Invalid input for order.')  
    return results

def list_by_district(neighborhoods_data, province_and_district):
    results = []
    order = input("Enter Ascending(a) or Descending(d):").strip().lower() 
    try:
        province_name, district_name = province_and_district.strip().split("/")
        district_name = district_name.replace('i','İ')
        province_name = province_name.replace('i','İ')
    except ValueError:
        print("Invalid input value. Use 'province/district' format.")
        return []

    for neighborhoods, province, district, town in neighborhoods_data:
        if district and district_name.upper().strip() == district.upper().strip(): 
                if province_name.upper().strip() == province.upper().strip(): 
                        results.append((neighborhoods, province, district, town))

    if not results:
        print("There is no match found.") 
        
    if order == 'a':
        results.sort(key=lambda x:locale.strxfrm(x[0]))
    elif order == 'd':
        results.sort(key=lambda x:locale.strxfrm(x[0]), reverse=True)
    else:
        print('Invalid input for order.')

    return results
def adding_neighborhood(neighborhoods_data,province_and_district):
    try:
        province_name, district_name = province_and_district.strip().split("/")
        district_name = district_name.replace('i','İ').upper()
        province_name = province_name.replace('i','İ').upper()
    except ValueError:
        print("Invalid input value. Use 'province/district' format.")
        
    while True: 
        results = [] 
        exists = False      
        new_neighborhood = input("Enter the name of the neighborhood you want to add:")
        new_neighborhood = new_neighborhood.replace('i','İ').upper()
        for neighborhoods, province, district, town in neighborhoods_data:
            if district:
                if district_name.upper().strip() == district.upper().strip(): 
                    if province_name.upper().strip() == province.upper().strip(): 
                        results.append((neighborhoods, province, district, town))
                        if new_neighborhood.upper().strip() == neighborhoods:
                            exists =True
                            break
                    
        if exists:
            print("This neighborhood is already exists.")
            
        else:
            results.append((new_neighborhood,province_name,district_name))
            neighborhoods_data.append((new_neighborhood,province_name,district_name))
            print(f"'{new_neighborhood}'added succesfully.")
            with open("neighborhoods.txt", "a", encoding="utf-8") as file:
               file.write(f"{new_neighborhood} {province_name} -> {district_name}\n")
            break
      
                                   
    if not results:
            print("There is no match found.")
            
    return  results



def delete_neighborhood(neighborhoods_data, province_and_district):
    try:
        province_name, district_name = province_and_district.strip().split("/")
        province_name = province_name.replace('i', 'İ').upper().strip()
        district_name = district_name.replace('i', 'İ').upper().strip()
    except ValueError:
        print("Invalid input. Use 'province/district' format.")
        return neighborhoods_data

    neighborhood_to_delete = input("Enter the name of the neighborhood to delete: ")
    neighborhood_to_delete = neighborhood_to_delete.replace('i', 'İ').upper().strip()

    # Silinecek tam satırı oluştur
    line_to_delete = f"{neighborhood_to_delete} {province_name} -> {district_name}"

    # Dosyadan satırları oku
    with open("neighborhoods.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    # Dosyaya yazarken silinecek satırı atla
    with open("neighborhoods.txt", "w", encoding="utf-8") as file:
        found = False
        for line in lines:
            if line.strip() == line_to_delete:
                found = True
                continue
            file.write(line)

    if found:
        # Veriden de çıkar
        neighborhoods_data = [item for item in neighborhoods_data if not (
            item[0] == neighborhood_to_delete and item[1] == province_name and item[2] == district_name
        )]
        print(f"'{neighborhood_to_delete}' deleted successfully.")
    else:
        print("Neighborhood not found. Please try again.")
        
    results = [
    (n, p, d, t)
    for n, p, d, t in neighborhoods_data
    if d and p and
       d.upper().strip() == district_name.upper().strip() and
       p.upper().strip() == province_name.upper().strip()
]

    return results,neighborhoods_data

def update_neighborhood(neighborhoods_data, province_and_district):
    while True:
        try:
            province_name, district_name = province_and_district.split("/")
            province_name = province_name.replace('i', 'İ').upper().strip()
            district_name = district_name.replace('i', 'İ').upper().strip()
        except ValueError:
            print("Invalid input format. Please use 'province/district'.")
            return [], neighborhoods_data

        old_name = input("Enter the name of the neighborhood to update: ").replace('i', 'İ').upper().strip()

        found = False
        for i, record in enumerate(neighborhoods_data):
            if (record[1] and record[2] and
                record[0].replace('i', 'İ').upper().strip() == old_name and
                record[1].replace('i', 'İ').upper().strip() == province_name and
                record[2].replace('i', 'İ').upper().strip() == district_name):

                new_name = input("Enter the new name for the neighborhood: ").replace('i', 'İ').upper().strip()

                # Bellekte güncelle
                new_record = (new_name, record[1], record[2])
                if len(record) == 4:
                    new_record += (record[3],)
                neighborhoods_data[i] = new_record

                # Dosyada eski satırı oluştur
                old_line = f"{old_name} {province_name} -> {district_name} -> {district_name}-DISTRICT CENTER\n"
                # Yeni satırı oluştur
                new_line = f"{new_name} {province_name} -> {district_name} -> {district_name}-DISTRICT CENTER\n"

                # Dosyayı oku ve güncelle
                with open("neighborhoods.txt", "r", encoding="utf-8") as file:
                    lines = file.readlines()

                with open("neighborhoods.txt", "w", encoding="utf-8") as file:
                    for line in lines:
                        if line.strip() == old_line.strip():
                            file.write(new_line)
                        else:
                            file.write(line)

                print(f"Neighborhood '{old_name}' updated to '{new_name}'.")
                found = True
                break

        if not found:
            print(f"Neighborhood '{old_name}' not found in {province_name}/{district_name}. Please try again.")
            continue

        updated_list = [
            record for record in neighborhoods_data
            if record[1] and record[2] and
               record[1].replace('i', 'İ').upper().strip() == province_name and
               record[2].replace('i', 'İ').upper().strip() == district_name
        ]

        return updated_list, neighborhoods_data




def move_neighborhood(neighborhoods_data):
    while True:
        try:
            source_input = input("Enter the current province/district (e.g., amasya/merzifon): ").strip()
            source_province, source_district = source_input.split("/")
            source_province = source_province.replace('i', 'İ').upper().strip()
            source_district = source_district.replace('i', 'İ').upper().strip()
        except ValueError:
            print("Invalid format. Use 'province/district'.")
            continue

        neighborhood_name = input("Enter the name of the neighborhood to move: ").replace('i', 'İ').upper().strip()

        found = False
        for i, record in enumerate(neighborhoods_data):
            if (record[1] and record[2] and
                record[0].replace('i', 'İ').upper().strip() == neighborhood_name and
                record[1].replace('i', 'İ').upper().strip() == source_province and
                record[2].replace('i', 'İ').upper().strip() == source_district):

                found = True

                try:
                    target_input = input("Enter the target province/district: ").strip()
                    target_province, target_district = target_input.split("/")
                    target_province = target_province.replace('i', 'İ').upper().strip()
                    target_district = target_district.replace('i', 'İ').upper().strip()
                except ValueError:
                    print("Invalid format. Use 'province/district'.")
                    continue

                # Güncelleme bellekte
                neighborhoods_data.pop(i)
                new_record = (neighborhood_name, target_province, target_district)
                neighborhoods_data.append(new_record)

               # Örnek:
                line_to_delete_province = source_province.upper()
                line_to_delete_district = source_district.upper()
                line_to_delete_neighborhood = neighborhood_name.upper()

                with open("neighborhoods.txt", "r", encoding="utf-8") as file:  
                    lines = file.readlines()

                with open("neighborhoods.txt", "w", encoding="utf-8") as file:
                    for line in lines:
                        line_upper = line.upper()
        # Eğer satırda province, district ve neighborhood geçiyorsa ve bunlar eşleşiyorsa satırı sil (yazma)
                        if (line_to_delete_province in line_upper and
                            line_to_delete_district in line_upper and
                            line_to_delete_neighborhood in line_upper):
                            continue  # Bu satırı atla, yani sil
                        else:
                            file.write(line)

                # Dosyaya yeni satırı ekle
                with open("neighborhoods.txt", "a", encoding="utf-8") as file:
                    file.write(f"{neighborhood_name} {target_province} -> {target_district}\n")

                print(f"Neighborhood '{neighborhood_name}' moved from {source_province}/{source_district} to {target_province}/{target_district}.")

                # Yeni yerdeki mahalleleri göster
                moved_list = [
                    record for record in neighborhoods_data
                    if record[1] and record[2] and
                       record[1].replace('i', 'İ').upper().strip() == target_province and
                       record[2].replace('i', 'İ').upper().strip() == target_district
                ]
                return moved_list, neighborhoods_data

        if not found:
            print(f"No neighborhood named '{neighborhood_name}' found in {source_province}/{source_district}. Try again.")

def read_neighborhoods_file(file_path="neighborhoods.txt"):
    data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue  # boş satır varsa atla
                parts = line.split(" ", 1)
                neighborhood = parts[0].strip()
                location = parts[1].split("->")
                province = location[0].strip()
                district = location[1].strip()
                town = location[2].strip() if len(location) > 2 else district
                data.append((neighborhood, province, district, town))
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    return data



import matplotlib.pyplot as plt
from collections import defaultdict

def plot_bar_by_district(data, province_name):
    district_counts = defaultdict(int)
    for neighborhood, province, district, town in data:
        if province.upper() == province_name.upper():
            district_counts[district] += 1

    if not district_counts:
        print(f"No data found for province '{province_name}'.")
        return

    plt.figure(figsize=(10, 6))
    plt.bar(district_counts.keys(), district_counts.values(), color='skyblue')
    plt.title(f"Neighborhood Counts by Districts in {province_name}")
    plt.xlabel("Districts")
    plt.ylabel("Number of Neighborhoods")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_pie_by_district(data, province_name):
    district_counts = defaultdict(int)
    for neighborhood, province, district, town in data:
        if province.upper() == province_name.upper():
            district_counts[district] += 1

    if not district_counts:
        print(f"No data found for province '{province_name}'.")
        return

    plt.figure(figsize=(8, 8))
    plt.pie(district_counts.values(), labels=district_counts.keys(), autopct='%1.1f%%')
    plt.title(f"Neighborhood Distribution by Districts in {province_name}")
    plt.show()


from collections import Counter
import statistics

def most_common_neighborhood(data):
    names = [n[0].upper() for n in data]
    counts = Counter(names)
    max_count = max(counts.values(), default=0)
    return [name for name, count in counts.items() if count == max_count]


def provinces_with_extreme_neighborhoods(data):
    province_counts = Counter([n[1].upper() for n in data])
    if not province_counts:
        return None, None
    min_province = min(province_counts.items(), key=lambda x: x[1])
    max_province = max(province_counts.items(), key=lambda x: x[1])
    return min_province, max_province


def average_and_std_by_province(data):
    province_counts = Counter([n[1].upper() for n in data])
    counts = list(province_counts.values())
    if not counts:
        return 0, 0
    avg = statistics.mean(counts)
    std_dev = statistics.stdev(counts) if len(counts) > 1 else 0
    return avg, std_dev