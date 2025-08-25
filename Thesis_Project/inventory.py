import tkinter as tk
from tkinter import ttk
import tkinter.messagebox
import customtkinter
from database_helpers import edit_product_byallcategories,new_product_byallcategories,new_inventoryitem_byallcategories,retrieve_inventory_by_inventory_id,retrieve_product_by_sku,retrieve_alloptions_bycolumn, retrieve_inventory_by_allcategories, edit_inventory_quantity_byinventoryid,return_name_fromuserid,delete_inventoryitem_byinventoryid
from login import login

class App(customtkinter.CTk):
    def __init__(self,user_id):
        super().__init__()

        #Set Up Basics
        self.title("Honnor Inventory Management System")
        self.geometry(f"{1000}x{600}")
        self.resizable(False,False)

        #grid layout
        self.columnconfigure(0,weight=1)
        self.columnconfigure(1,weight = 4)
        self.rowconfigure(0,weight=20)
        self.rowconfigure(1,weight =1)

        scrollable_inventory_frame = customtkinter.CTkScrollableFrame(self)
        scrollable_inventory_frame.grid(row=0,column=1,sticky="news")
        
        #Set up top level window
        self.product_window =None
        self.addproduct_window = None
        self.editproduct_window = None
        self.addinventoryitem_window = None

        #current filter 
        global current_filter 
        current_filter= ['%','%','%','%']

        def refresh_app():
            self.destroy()
            App(user_id)

        def clear_frame(frame):
            for widget in frame.winfo_children():
                widget.destroy()

        def print_inventory(user_id, sku_number = "%",category = "%",color ="%",size="%"):
            font = ("Courier",12)
            customtkinter.CTkButton(scrollable_inventory_frame,font=font,bg_color = "grey",fg_color="grey",hover =False,text =string_botton_manipulation(),anchor ="w").pack(fill = "x")
            results = retrieve_inventory_by_allcategories(user_id,sku_number,category,color,size)
            if len(results) == 0:
                customtkinter.CTkButton(scrollable_inventory_frame,font=font,bg_color = "white",fg_color="white",hover =False,text ="No Items Found",anchor ="w",text_color="black").pack(fill = "x")
            else:
                for result in results:
                    inventory_id = result[0]
                    sku_number = result[2] 
                    category = result[3]
                    color = result[4] 
                    size = result[5]
                    quantity = result[6] 
                    customtkinter.CTkButton(scrollable_inventory_frame,font =font, bg_color = "light blue",fg_color="light blue",text_color= "black",text = string_botton_manipulation(sku_number,category,color,size,quantity),anchor ="w",command = lambda value=inventory_id :product_window(value)).pack(fill ="x")
           
        def product_window(inventory_id):

            #Helper Functions
            def quantity_entry(type):
                        if type == "Add":
                            try:
                                value = int(quantity_add_entry_var.get())
                                new_quantity = quantity + value
                            except:
                                return
                        elif type == "Subtract":
                            try:
                                value = int(quantity_subtract_entry_var.get())
                                new_quantity = quantity - value
                            except:
                                return
                        elif type == "Set":
                            try:
                                value = int(quantity_set_entry_var.get())
                                new_quantity = value
                            except:
                                return
                            
                        sku_filter = current_filter[0]
                        category_filter = current_filter[1]
                        color_filter = current_filter[2]
                        size_filter = current_filter[3]
                        edit_inventory_quantity_byinventoryid(inventory_id,new_quantity)
                        clear_frame(scrollable_inventory_frame)
                        print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)

            def delete_inventory_item(inventory_id):
        
                #Reprint updated inventory
                sku_filter = current_filter[0]
                category_filter = current_filter[1]
                color_filter = current_filter[2]
                size_filter = current_filter[3]
                delete_inventoryitem_byinventoryid(inventory_id)
                clear_frame(scrollable_inventory_frame)
                print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)
                self.product_window.destroy()


            if self.product_window is None or not self.product_window.winfo_exists():
                
                self.product_window = customtkinter.CTkToplevel(self)
                result = retrieve_inventory_by_inventory_id(inventory_id)
                sku_number = result[2]
                color = result[4] 
                size = result[5]
                quantity = result[6] 

                product_details = retrieve_product_by_sku(user_id,sku_number)
                name = product_details[2]
                description = product_details[4]

                #window set up
                self.product_window.title(f"Product Report: {sku_number}")
                self.product_window.geometry("400x400")
                self.product_window.resizable(False,False)
                self.product_window.rowconfigure(0,weight = 1)
                self.product_window.rowconfigure(1,weight = 1)
                self.product_window.rowconfigure(2,weight = 1)
                self.product_window.columnconfigure(0,weight =1)
                
                #Description Aspect
                description_frame = customtkinter.CTkFrame(self.product_window, corner_radius=0,fg_color = "light blue")
                description_frame.grid(row=0,column=0,sticky = "news",padx = 10, pady=10)
                customtkinter.CTkLabel(description_frame,height = 250, width = 300,font =("Roboto",18),justify="left",anchor = "nw",text_color="Black",text = 
f'''Product Specifics
--------------------------------------------------------------------------------------
Name: {name}
SKU Number: {sku_number}
Description: {description}

Current Item Specifics 
--------------------------------------------------------------------------------------
Color: {color}
Size: {size}
Quantity: {quantity}''').pack(fill = "both",padx = 10, pady =10)
                
                #Quantity Modify Entry and Modfiy Buttons
                inventory_modify_frame = customtkinter.CTkFrame(self.product_window, height = 50,corner_radius=0,fg_color = "light grey")
                inventory_modify_frame.grid(row=1,column=0,sticky = "news")
                inventory_modify_frame.rowconfigure(0,weight =1)
                inventory_modify_frame.columnconfigure(0,weight =1)
                inventory_modify_frame.columnconfigure(1,weight =3)
                inventory_modify_frame.columnconfigure(2,weight =1)
                inventory_modify_frame.columnconfigure(3,weight =3)
                inventory_modify_frame.columnconfigure(4,weight =1)
                inventory_modify_frame.columnconfigure(5,weight =3)

                #ADD
                quantity_add_entry_var = customtkinter.StringVar()
                quantity_add_entry = customtkinter.CTkEntry(inventory_modify_frame,width = 50,textvariable= quantity_add_entry_var)
                quantity_add_entry.grid(row=0, column=0,sticky = "e",padx =10)
                quantity_add_button = customtkinter.CTkButton(inventory_modify_frame,height =30,width = 50, text ="Add",command = lambda value="Add":quantity_entry(value),fg_color="grey")
                quantity_add_button.grid(row=0,column=1,sticky ="w")
                
                #SUBTRACT
                quantity_subtract_entry_var = customtkinter.StringVar()
                quantity_subtract_entry = customtkinter.CTkEntry(inventory_modify_frame,width = 50,textvariable= quantity_subtract_entry_var)
                quantity_subtract_entry.grid(row=0, column=2,sticky = "e",padx =10)
                quantity_subtract_button = customtkinter.CTkButton(inventory_modify_frame,height =30,width = 50, text ="Subtract",command = lambda value="Subtract":quantity_entry(value),fg_color="grey")
                quantity_subtract_button.grid(row=0,column=3,sticky ="w")

                #SUBTRACT
                quantity_set_entry_var = customtkinter.StringVar()
                quantity_set_entry = customtkinter.CTkEntry(inventory_modify_frame,width = 50,textvariable= quantity_set_entry_var)
                quantity_set_entry.grid(row=0, column=4,sticky = "e",padx =10)
                quantity_set_button = customtkinter.CTkButton(inventory_modify_frame,height =30,width = 50, text ="Set",command = lambda value="Set":quantity_entry(value),fg_color="grey")
                quantity_set_button.grid(row=0,column=5,sticky ="w")

                #DELETE BUTTON
                delete_inventoryproduct_frame = inventory_modify_frame = customtkinter.CTkFrame(self.product_window, height = 50,corner_radius=0,fg_color = "grey")
                delete_inventoryproduct_frame.grid(row=2,column=0,sticky = "news")
                delete_inventoryproduct_frame.rowconfigure(0,weight =1)
                delete_inventoryproduct_frame.columnconfigure(0,weight =1)
                delete_button = customtkinter.CTkButton(delete_inventoryproduct_frame,fg_color = "grey",text = "Delete From Inventory",text_color="white",command = lambda value=inventory_id:delete_inventory_item(inventory_id))
                delete_button.grid(row = 0,column = 0,sticky = "news")
                

            else:
                self.product_window.focus()
  
        def string_botton_manipulation(sku_number = "sku_number",category ="category",color = "color", size = "size", quantity = "quantity"): 
            string = f"{sku_number:<20} {category:<20} {color:<20}{size:<20}{quantity:<20}"
            return string
        


        scrollable_inventory_frame = customtkinter.CTkScrollableFrame(self)
        scrollable_inventory_frame.grid(row=0,column=1,sticky="news")
        
        print_inventory(user_id)
        #SIDEBAR FRAME (Left Side)
        ###################################################################################################

        #windows 
        def addproduct_window():
            def addproduct(product_values):
                name = product_values[0].get()
                sku = product_values[1].get()
                description = product_values[2].get()
                if name == "":
                    return
                if sku == "":
                    return
                if description == "":
                    return
                
                sku_filter = current_filter[0]
                category_filter = current_filter[1]
                color_filter = current_filter[2]
                size_filter = current_filter[3]
                new_product_byallcategories(user_id,name,sku,description)
                clear_frame(scrollable_inventory_frame)
                print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)
                self.addproduct_window.destroy()
            

            if self.addproduct_window is None or not self.addproduct_window.winfo_exists():
                
                self.addproduct_window = customtkinter.CTkToplevel(self)
                #window set up
                self.addproduct_window.title(f"Add Product")
                self.addproduct_window.geometry("400x150")
                self.addproduct_window.resizable(False,False)
                self.addproduct_window.rowconfigure(0,weight = 1)
                self.addproduct_window.rowconfigure(1,weight = 1)
                self.addproduct_window.columnconfigure(0,weight = 1)

                #frame set up
                productentryfields_frame = customtkinter.CTkFrame(self.addproduct_window,height=180,fg_color="light grey",corner_radius=0)
                productentryfields_frame.grid(row =0,column=0, sticky="news")
                productentryfields_frame.rowconfigure(0,weight = 1)
                productentryfields_frame.rowconfigure(1,weight = 1)
                productentryfields_frame.rowconfigure(2,weight = 1)
                productentryfields_frame.columnconfigure(0,weight = 1)
                productentryfields_frame.columnconfigure(1,weight = 1)

                productaddconfirmbutton_frame = customtkinter.CTkFrame(self.addproduct_window,height =20)
                productaddconfirmbutton_frame.grid(row = 1,column = 0,sticky = "news")
                productaddconfirmbutton_frame.rowconfigure(0,weight = 1)
                productaddconfirmbutton_frame.columnconfigure(0,weight = 1)

                #product labels
                name_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "light grey",text = "Name",width = 150)
                name_label.grid(row=0,column=0,sticky = "news")
                sku_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "grey",text = "SKU Number",text_color="white")
                sku_label.grid(row=1,column=0,sticky = "news")
                description_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "light grey",text = "Description")
                description_label.grid(row=2,column=0,sticky = "news")

                #entryboxes
                name_entry_var = customtkinter.StringVar()
                name_entry = customtkinter.CTkEntry(productentryfields_frame,textvariable = name_entry_var,corner_radius=0)
                name_entry.grid(row=0,column = 1,sticky = "news")
                sku_entry_var = customtkinter.StringVar()
                sku_entry = customtkinter.CTkEntry(productentryfields_frame,textvariable = sku_entry_var,corner_radius=0)
                sku_entry.grid(row=1,column = 1,sticky = "news")
                description_entry_var = customtkinter.StringVar()
                description_entry = customtkinter.CTkEntry(productentryfields_frame,textvariable = description_entry_var,corner_radius=0)
                description_entry.grid(row=2,column = 1,sticky = "news")

                #confirm button
                addproductconfirmbutton = customtkinter.CTkButton(productaddconfirmbutton_frame,text = "Confirm",height =20,fg_color="light blue",corner_radius=0,text_color="black",command= lambda value = [name_entry_var,sku_entry_var,description_entry_var]:addproduct(value))
                addproductconfirmbutton.grid(row=0, column=0, sticky="news")

        def editproduct_window():

            def editproduct(product_values):
                name = product_values[0].get()
                sku = product_values[1].get()
                description = product_values[2].get()
                if name == "":
                    return
                if sku == "":
                    return
                if description == "":
                    return
                sku_filter = current_filter[0]
                category_filter = current_filter[1]
                color_filter = current_filter[2]
                size_filter = current_filter[3]
                edit_product_byallcategories(user_id,name,sku,description)
                clear_frame(scrollable_inventory_frame)
                print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)
                self.editproduct_window.destroy()




            if self.editproduct_window is None or not self.editproduct_window.winfo_exists():
                
                self.editproduct_window = customtkinter.CTkToplevel(self)
                #window set up
                self.editproduct_window.title(f"Edit Product")
                self.editproduct_window.geometry("400x150")
                self.editproduct_window.resizable(False,False)
                self.editproduct_window.rowconfigure(0,weight = 1)
                self.editproduct_window.rowconfigure(1,weight = 1)
                self.editproduct_window.columnconfigure(0,weight = 1)

                #frame set up
                productentryfields_frame = customtkinter.CTkFrame(self.editproduct_window,height=180,fg_color="light grey",corner_radius=0)
                productentryfields_frame.grid(row =0,column=0, sticky="news")
                productentryfields_frame.rowconfigure(0,weight = 1)
                productentryfields_frame.rowconfigure(1,weight = 1)
                productentryfields_frame.rowconfigure(2,weight = 1)
                productentryfields_frame.columnconfigure(0,weight = 1)
                productentryfields_frame.columnconfigure(1,weight = 1)

                producteditconfirmbutton_frame = customtkinter.CTkFrame(self.editproduct_window,height =20)
                producteditconfirmbutton_frame.grid(row = 1,column = 0,sticky = "news")
                producteditconfirmbutton_frame.rowconfigure(0,weight = 1)
                producteditconfirmbutton_frame.columnconfigure(0,weight = 1)

                #product labels
                name_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "light grey",text = "Name",width = 150)
                name_label.grid(row=0,column=0,sticky = "news")
                sku_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "grey",text = "SKU Number",text_color="white")
                sku_label.grid(row=1,column=0,sticky = "news")
                description_label = customtkinter.CTkLabel(productentryfields_frame,fg_color = "light grey",text = "Description")
                description_label.grid(row=2,column=0,sticky = "news")

                #entryboxes
                name_entry_var = customtkinter.StringVar()
                name_entry = customtkinter.CTkEntry(productentryfields_frame,textvariable = name_entry_var,corner_radius=0)
                name_entry.grid(row=0,column = 1,sticky = "news")
                description_entry_var = customtkinter.StringVar()
                description_entry = customtkinter.CTkEntry(productentryfields_frame,textvariable = description_entry_var,corner_radius=0)
                description_entry.grid(row=2,column = 1,sticky = "news")

                #dropbox
                sku_numbers = retrieve_alloptions_bycolumn(user_id,'sku_number','users.products')
                list_sku_numbers = format_columnreturn(sku_numbers)
                sku_dropdown_var = customtkinter.StringVar(value="---")
                sku_dropdown = customtkinter.CTkOptionMenu(productentryfields_frame,values=list_sku_numbers,variable=sku_dropdown_var,fg_color="light grey",corner_radius=0,text_color="black")
                sku_dropdown.grid(row=1,column = 1,sticky = "news")

                #confirm button
                editproductconfirmbutton = customtkinter.CTkButton(producteditconfirmbutton_frame,text = "Confirm",height =20,fg_color="light blue",corner_radius=0,text_color="black",command= lambda value = [name_entry_var,sku_dropdown_var,description_entry_var]:editproduct(value))
                editproductconfirmbutton.grid(row=0, column=0, sticky="news")

        def addinventoryitem_window():

            #Helper Fucntion
            def additemtoinventory(input_values):
                sku = input_values[0].get()
                category = input_values[1].get()
                color = input_values[2].get()
                size = input_values[3].get()
                try:
                    quantity = int(input_values[4].get())
                except:
                    return
                if sku == "---":
                    return
                if category == "":
                    category = "---"
                if color == "":
                    color = "---"
                if size == "":
                    size = "---"

                sku_filter = current_filter[0]
                category_filter = current_filter[1]
                color_filter = current_filter[2]
                size_filter = current_filter[3]
                new_inventoryitem_byallcategories(user_id,sku,category,color,size,quantity)
                clear_frame(scrollable_inventory_frame)
                print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)
                self.addinventoryitem_window.destroy()


            if self.addinventoryitem_window is None or not self.addinventoryitem_window.winfo_exists():
                
                self.addinventoryitem_window = customtkinter.CTkToplevel(self)
                #window set up
                self.addinventoryitem_window.title(f"Add Inventory Item")
                self.addinventoryitem_window.geometry("400x200")
                self.addinventoryitem_window.resizable(False,False)
                self.addinventoryitem_window.rowconfigure(0,weight = 1)
                self.addinventoryitem_window.rowconfigure(1,weight = 1)
                self.addinventoryitem_window.columnconfigure(0,weight = 1)
                

                #frame set up
                inventoryentryfields_frame = customtkinter.CTkFrame(self.addinventoryitem_window,height=150,fg_color="light grey",corner_radius=0)
                inventoryentryfields_frame.grid(row =0,column=0, sticky="news")
                inventoryentryfields_frame.rowconfigure(0,weight = 1)
                inventoryentryfields_frame.rowconfigure(1,weight = 1)
                inventoryentryfields_frame.rowconfigure(2,weight = 1)
                inventoryentryfields_frame.rowconfigure(3,weight = 1)
                inventoryentryfields_frame.rowconfigure(4,weight = 1)
                inventoryentryfields_frame.columnconfigure(0,weight = 1)
                inventoryentryfields_frame.columnconfigure(1,weight = 1)

                addtoinventorybutton_frame = customtkinter.CTkFrame(self.addinventoryitem_window,height =50)
                addtoinventorybutton_frame.grid(row = 1,column = 0,sticky = "news")
                addtoinventorybutton_frame.rowconfigure(0,weight = 1)
                addtoinventorybutton_frame.columnconfigure(0,weight = 1)

                
                #inventory labels
                sku_label = customtkinter.CTkLabel(inventoryentryfields_frame,fg_color = "light grey",text = "SKU Number",width =180)
                sku_label.grid(row=0,column=0,sticky = "news")
                category_label = customtkinter.CTkLabel(inventoryentryfields_frame,fg_color = "grey",text = "Category",text_color="white")
                category_label.grid(row=1,column=0,sticky = "news")
                color_label = customtkinter.CTkLabel(inventoryentryfields_frame,fg_color = "light grey",text = "Color")
                color_label.grid(row=2,column=0,sticky = "news")
                size_label = customtkinter.CTkLabel(inventoryentryfields_frame,fg_color = "grey",text = "Size",text_color="white")
                size_label.grid(row=3,column=0,sticky = "news")
                quantity_label = customtkinter.CTkLabel(inventoryentryfields_frame,fg_color = "light grey",text = "Quantity")
                quantity_label.grid(row=4,column=0,sticky = "news")

                #dropbox
                sku_numbers = retrieve_alloptions_bycolumn(user_id,'sku_number','users.products')
                list_sku_numbers = format_columnreturn(sku_numbers)
                sku_dropdown_var = customtkinter.StringVar(value="---")
                sku_dropdown = customtkinter.CTkOptionMenu(inventoryentryfields_frame,values=list_sku_numbers,variable=sku_dropdown_var,fg_color="grey",corner_radius=0,text_color="black")
                sku_dropdown.grid(row=0,column = 1,sticky = "news")

                #entryboxes
                category_entry_var = customtkinter.StringVar()
                category_entry = customtkinter.CTkEntry(inventoryentryfields_frame,textvariable = category_entry_var,corner_radius=0)
                category_entry.grid(row=1,column = 1,sticky = "news")
                color_entry_var = customtkinter.StringVar()
                color_entry = customtkinter.CTkEntry(inventoryentryfields_frame,textvariable = color_entry_var,corner_radius=0)
                color_entry.grid(row=2,column = 1,sticky = "news")
                size_entry_var = customtkinter.StringVar()
                size_entry = customtkinter.CTkEntry(inventoryentryfields_frame,textvariable = size_entry_var,corner_radius=0)
                size_entry.grid(row=3,column = 1,sticky = "news")
                quantity_entry_var = customtkinter.StringVar()
                quantity_entry = customtkinter.CTkEntry(inventoryentryfields_frame,textvariable = quantity_entry_var,corner_radius=0)
                quantity_entry.grid(row=4,column = 1,sticky = "news")
                
                
                #confirm button
                addinventoryconfirmbutton = customtkinter.CTkButton(addtoinventorybutton_frame,text = "Confirm",height =20,fg_color="light blue",corner_radius=0,text_color="black",command= lambda value = [sku_dropdown_var,category_entry_var,color_entry_var,size_entry_var,quantity_entry_var]:additemtoinventory(value))
                addinventoryconfirmbutton.grid(row=0, column=0, sticky="news")

        
        #sidebar apperance
        self.sidebar_frame = customtkinter.CTkFrame(self,corner_radius=0,fg_color="grey",width = 150,height =50)
        self.sidebar_frame.grid(row=0,column=0,sticky ="news")
        self.sidebar_frame.columnconfigure(0,weight=1)
        self.sidebar_frame.rowconfigure(0,weight=1)
        self.sidebar_frame.rowconfigure(1,weight=1)
        self.sidebar_frame.rowconfigure(2,weight=1)
        self.sidebar_frame.rowconfigure(3,weight=1)
        self.sidebar_frame.rowconfigure(4,weight=1)

        name = return_name_fromuserid(user_id)
        header_text = f'''
Welcome Back,
{name}
'''

        sidebar_header = customtkinter.CTkLabel(self.sidebar_frame,text = header_text,font = ("Roboto",22),fg_color="grey",width =130,corner_radius=15,text_color="white")
        sidebar_header.grid(row = 0,column = 0,sticky = "ew")

        sidebar_button1 = customtkinter.CTkButton(self.sidebar_frame,text = "Add Product",fg_color = "white",text_color="black",command = addproduct_window)
        sidebar_button2 = customtkinter.CTkButton(self.sidebar_frame,text = "Edit Product",fg_color = "white",text_color="black",command = editproduct_window)
        sidebar_button3 = customtkinter.CTkButton(self.sidebar_frame,text = "Add Inventory Item",fg_color = "white",text_color="black",command=addinventoryitem_window)
        sidebar_button4 = customtkinter.CTkButton(self.sidebar_frame,text = "Logout",fg_color = "white",text_color="black",command = self.destroy)
        
        sidebar_button1.grid(row = 1,column =0,sticky= "n")
        sidebar_button2.grid(row = 2,column =0,sticky= "n")
        sidebar_button3.grid(row = 3,column =0,sticky= "n")
        sidebar_button4.grid(row = 4,column =0,sticky= "n")


                                                
        #APPERANCE FRAME (Bottom Left)                                
        ###################################################################################################
        #Helper Function
        def change_appearance_mode_event(new_appearance_mode: str):
            customtkinter.set_appearance_mode(new_appearance_mode)


        self.apperance_frame = customtkinter.CTkFrame(self, corner_radius=0)
        self.apperance_frame.grid(row = 1, column = 0, sticky = "news")
        self.appearance_mode_label = customtkinter.CTkLabel(self.apperance_frame, text="Appearance Mode:", anchor="n").pack()
        self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(self.apperance_frame, values=["Light", "Dark"],command=change_appearance_mode_event).pack()
        
        #FILTER FRAME (Bottom Right)
        ###################################################################################################
        #Helper Functions
        def toggle_dropdown():
            
            if filter_frame.checkbox_var.get():
                filter_frame.dropdown.configure(state="normal")
            else:
                filter_frame.dropdown.configure(state="disabled")
            
            if filter_frame.checkbox2_var.get():
                filter_frame.dropdown2.configure(state="normal")
            else:
                filter_frame.dropdown2.configure(state="disabled")
            
            if filter_frame.checkbox3_var.get():
                filter_frame.dropdown3.configure(state="normal")
            else:
                filter_frame.dropdown3.configure(state="disabled")

            if filter_frame.checkbox4_var.get():
                filter_frame.dropdown4.configure(state="normal")
            else:
                filter_frame.dropdown4.configure(state="disabled")
        

        def format_columnreturn(column_list):
            return_list = []
            for column_tuple in column_list:
                if column_tuple[0] != None:
                    return_list.append(column_tuple[0])
            return return_list
        
        def filter_options():

            sku_filter = filter_frame.dropdown_var.get()
            if filter_frame.checkbox_var.get() and sku_filter != "Sku Number":
                pass
            else:
                sku_filter = '%'

            category_filter = filter_frame.dropdown2_var.get()
            if filter_frame.checkbox2_var.get() and category_filter != "Category":
                pass
            else:
                category_filter = '%'

            color_filter = filter_frame.dropdown3_var.get()
            if filter_frame.checkbox3_var.get() and category_filter != "Color":
                pass
            else:
                color_filter = '%'

            size_filter = filter_frame.dropdown4_var.get()
            if filter_frame.checkbox4_var.get() and category_filter != "Size":
                pass
            else:
                size_filter = '%' 
            global current_filter
            current_filter =[sku_filter,category_filter,color_filter,size_filter]
            clear_frame(scrollable_inventory_frame)
            print_inventory(user_id,sku_filter,category_filter,color_filter,size_filter)
 
                

        #Values used for drop boxes
        sku_numbers = retrieve_alloptions_bycolumn(user_id,'sku_number')
        list_sku_numbers = format_columnreturn(sku_numbers)

        categories = retrieve_alloptions_bycolumn(user_id,'category')
        list_categories = format_columnreturn(categories)

        colors = retrieve_alloptions_bycolumn(user_id,'color')
        list_colors = format_columnreturn(colors)
        
        sizes = retrieve_alloptions_bycolumn(user_id,'size')
        list_sizes = format_columnreturn(sizes)



        #Frame Config
        filter_frame = customtkinter.CTkFrame(self,corner_radius=0,fg_color="white")
        filter_frame.grid(row = 1,column = 1,sticky = "news")
        filter_frame.grid_rowconfigure(0, weight = 1)
        filter_frame.grid_columnconfigure(0, weight = 1)
        filter_frame.grid_columnconfigure(1, weight = 3)
        filter_frame.grid_columnconfigure(2, weight = 1)
        filter_frame.grid_columnconfigure(3, weight = 3)
        filter_frame.grid_columnconfigure(4, weight = 1)
        filter_frame.grid_columnconfigure(5, weight = 3)
        filter_frame.grid_columnconfigure(6, weight = 1)
        filter_frame.grid_columnconfigure(7, weight = 3)
        filter_frame.grid_columnconfigure(8, weight = 3)

        #Checkbox Configs
        filter_frame.checkbox_var = customtkinter.BooleanVar()
        filter_frame.checkbox2_var = customtkinter.BooleanVar()
        filter_frame.checkbox3_var = customtkinter.BooleanVar()
        filter_frame.checkbox4_var = customtkinter.BooleanVar()
        filter_frame.checkbox = customtkinter.CTkCheckBox(filter_frame,width =20,height =20,checkbox_height=20,checkbox_width=20, text=None,variable=filter_frame.checkbox_var,command=toggle_dropdown)
        filter_frame.checkbox2 = customtkinter.CTkCheckBox(filter_frame,width =20,height =20,checkbox_height=20,checkbox_width=20, text=None,variable=filter_frame.checkbox2_var,command = toggle_dropdown)
        filter_frame.checkbox3 = customtkinter.CTkCheckBox(filter_frame,width =20,height =20,checkbox_height=20,checkbox_width=20, text=None,variable=filter_frame.checkbox3_var, command= toggle_dropdown)
        filter_frame.checkbox4 = customtkinter.CTkCheckBox(filter_frame,width =20,height =20,checkbox_height=20,checkbox_width=20, text=None,variable=filter_frame.checkbox4_var, command= toggle_dropdown)
        filter_frame.checkbox.grid(row =0, column =0,sticky = "e",pady =10)
        filter_frame.checkbox2.grid(row =0,column =2,sticky = "e",pady =10)
        filter_frame.checkbox3.grid(row =0,column =4,sticky = "e",pady =10)
        filter_frame.checkbox4.grid(row =0,column =6,sticky = "e",pady =10)

       
        #Dropdown Configs
        filter_frame.dropdown_var = customtkinter.StringVar(value="Sku Number") 
        filter_frame.dropdown2_var = customtkinter.StringVar(value="Category") 
        filter_frame.dropdown3_var = customtkinter.StringVar(value="Color") 
        filter_frame.dropdown4_var = customtkinter.StringVar(value="Size") 
        filter_frame.dropdown = customtkinter.CTkOptionMenu(filter_frame,values=list_sku_numbers,variable=filter_frame.dropdown_var,state="disabled",width = 100, height =20)
        filter_frame.dropdown2 = customtkinter.CTkOptionMenu(filter_frame,values=list_categories,variable=filter_frame.dropdown2_var,state="disabled",width = 100, height =20)
        filter_frame.dropdown3 = customtkinter.CTkOptionMenu(filter_frame,values=list_colors,variable=filter_frame.dropdown3_var,state="disabled",width = 100, height =20)
        filter_frame.dropdown4 = customtkinter.CTkOptionMenu(filter_frame,values=list_sizes,variable=filter_frame.dropdown4_var,state="disabled",width = 100, height =20)
        filter_frame.dropdown.grid(row=0,column=1,sticky ="w")
        filter_frame.dropdown2.grid(row=0,column=3,sticky ="w")
        filter_frame.dropdown3.grid(row=0,column=5,sticky ="w")
        filter_frame.dropdown4.grid(row=0,column=7,sticky ="w")


        #Button Config
        filter_frame.button = customtkinter.CTkButton(filter_frame,text = "Filter",fg_color="black",command=filter_options)
        filter_frame.button.grid(row =0, column = 8)




if __name__ == "__main__":
    user_id = login()
    if user_id != None:
        app = App(user_id)
        app.mainloop()

    