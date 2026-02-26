import neighborhoods_module 

def main():
  
    neighborhoods_data =neighborhoods_module.read_neighborhoods_file()
    
 
    while True:
        
        print("\n1.Exact match search.")
        print("2.Partial match search.")
        print('3.List by province.')
        print('4.List by province/district.')
        print('5.Add a neighborhood.')
        print('6.Delete a neighborhood.')
        print('7.Update a neighborhood.')
        print('8.Move a neighborhood.')
        print('9.Bar chart.')
        print('10.Pie chart.')
        print('11.Most common neighborhood name(s).')
        print('12.Province with fewest/most neighborhoods.')
        print('13.Average neighborhoods per province and standart deviation.\n')
        choice = input("Please select an option between 1 and 13:")
   
        if choice == '1':
            search_name = input("Enter the exact name:").replace('i','İ')
            results = neighborhoods_module.search_exact_match(neighborhoods_data,search_name)
            if results:
                for item in results:
                    print(f'neighborhood:{item[0]},province:{item[1]},district:{item[2]},town:{item[3]}')
            else:
                print("No exact match found.")
                
        elif choice =='2':
            search_name = input("Enter the partial name: ").replace('i','İ')     
            results = neighborhoods_module.search_partial_match(neighborhoods_data,search_name)
            if results:
                for item in results:
                    print(f'neighborhood:{item[0]},province:{item[1]},district:{item[2]},town:{item[3]}')
            else:
                print(f"No partial match found.")

        elif choice == '3': 
            province_name = input("Enter the name of the province:")
            results = neighborhoods_module.list_by_province(neighborhoods_data,province_name)
            for item in results:
                print(f"province:{item[1]}, district:{item[2]}, neighborhood:{item[0]}")
                
        elif choice == '4':
            province_and_district = input ("Enter the name of the province/district:")
            results = neighborhoods_module.list_by_district(neighborhoods_data,province_and_district) 
            for item in results:
                print(f"province:{item[1]},district:{item[2]},neighborhood:{item[0]}")
        
        elif choice == '5':
            province_and_district = input ("Enter the name of the province/district:")
            results = neighborhoods_module.adding_neighborhood(neighborhoods_data,province_and_district)  
            for item in results:
                print(f"province:{item[1]}, district:{item[2]}, neighborhood:{item[0]}")
        
        elif choice == '6':
            province_and_district = input("Enter the name of the province/district (Province/District): ")
            results, neighborhoods_data = neighborhoods_module.delete_neighborhood(neighborhoods_data, province_and_district)
            for item in results:
                print(f"province: {item[1]}, district: {item[2]}, neighborhood: {item[0]}")
                
        elif choice == '7':
            province_and_district=input("Enter the name of the province/district:")
            updated_results,neighborhoods_data = neighborhoods_module.update_neighborhood(neighborhoods_data,province_and_district)
            for item in updated_results:
                print(f'province:{item[1]}, district:{item[2]}, neighborhood:{item[0]}')
        
        elif choice =='8':
            moved_list,neighborhoods_data = neighborhoods_module.move_neighborhood(neighborhoods_data)
            for item in moved_list:
                print(f'province:{item[1]}, district:{item[2]}, neighborhood:{item[0]}')
                
        elif choice == '9':
            province_name = input("Enter the province for bar chart: ").replace("i","İ")
            neighborhoods_module.plot_bar_by_district(neighborhoods_data, province_name)
            
        elif choice == '10':
            province_name = input("Enter the province for pie chart: ").replace("i","İ")
            neighborhoods_module.plot_pie_by_district(neighborhoods_data, province_name)
         
        elif choice == '11':
            result = neighborhoods_module.most_common_neighborhood(neighborhoods_data)
            print("Most common neighborhood name(s):", result)

        elif choice == '12':
            min_p, max_p = neighborhoods_module.provinces_with_extreme_neighborhoods(neighborhoods_data)
            print("Province with fewest neighborhoods:", min_p)
            print("Province with most neighborhoods:", max_p)

        elif choice == '13':
            avg, std = neighborhoods_module.average_and_std_by_province(neighborhoods_data)
            print(f"Average neighborhoods per province: {avg:.2f}")
            print(f"Standard deviation: {std:.2f}") 
                               
        else:
            print("Invalid number!")
            break
   
   
if __name__ == "__main__":
    main()