import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

lock = "on"
fn = "gold.txt"
gold_items = {}
items_list = []
total_all_orders = 0

# ==================== توابع اعتبارسنجی ====================
def Set_Int(value, min_val, max_val):
    try:
        if isinstance(value, str):
            value = value.replace(",", "")
        num = int(value)
        if min_val <= num <= max_val:
            return num
        else:
            messagebox.showwarning("خطا", f"عدد باید بین {min_val:,} تا {max_val:,} باشد!")
            return -1
    except:
        messagebox.showwarning("خطا", "لطفاً یک عدد صحیح وارد کنید!")
        return -1

def Set_Float(value, min_val, max_val):
    try:
        if isinstance(value, str):
            value = value.replace(",", "")
        num = float(value)
        if min_val <= num <= max_val:
            return num
        else:
            messagebox.showwarning("خطا", f"عدد باید بین {min_val:,} تا {max_val:,} باشد!")
            return -1
    except:
        messagebox.showwarning("خطا", "لطفاً یک عدد وارد کنید!")
        return -1

def Set_Itemname(value):
    if not value or len(value.strip()) < 2:
        messagebox.showwarning("خطا", "نام طلا باید حداقل 2 کاراکتر باشد!")
        return -1
    return value.strip()

# ==================== توابع فایل ====================
def Get_From_File_To_Dic():
    global gold_items, items_list
    gold_items = {}
    items_list = []
    
    try:
        with open(fn, "r", encoding="utf-8") as fp:
            for line in fp:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) < 8:
                    continue
                
                item_name = parts[0]
                try:
                    weight = float(parts[1])  # وزن طلا (گرم)
                    karat = float(parts[2])   # عیار طلا
                    gold_price_per_gram = float(parts[3])  # قیمت هر گرم طلا
                    workmanship_cost = float(parts[4])     # هزینه اجرت
                    tax_percent = float(parts[5])         # درصد مالیات
                    stone_price = float(parts[6])         # قیمت سنگ
                    serial_num = parts[7]                 # شماره سریال
                    
                    gold_items[item_name] = [
                        weight, karat, gold_price_per_gram, workmanship_cost,
                        tax_percent, stone_price, serial_num
                    ]
                except ValueError:
                    continue
        
        items_list = list(gold_items.keys())
        
    except FileNotFoundError:
        # داده‌های پیش‌فرض برای طلا
        default_data = {
            "دستبند عروس 18 عیار": [10.5, 18, 2500000, 500000, 9, 1500000, "1001"],
            "گردنبند الماس نشان": [7.2, 21, 2800000, 800000, 9, 5000000, "1002"],
            "انگشتر نگین یاقوت": [3.8, 18, 2500000, 300000, 9, 2000000, "1003"],
            "سرویس کامل طلا": [45.0, 18, 2500000, 2500000, 9, 10000000, "1004"],
            "گوشواره مروارید": [4.2, 24, 3200000, 250000, 9, 800000, "1005"]
        }
        gold_items.update(default_data)
        items_list = list(gold_items.keys())
        Save_To_File()
    except Exception as e:
        print(f"خطا: {e}")

def Save_To_File():
    try:
        with open(fn, "w", encoding="utf-8") as fp:
            for key, values in gold_items.items():
                line = f"{key},{values[0]},{values[1]},{values[2]},{values[3]},{values[4]},{values[5]},{values[6]}\n"
                fp.write(line)
        messagebox.showinfo("موفقیت", "اطلاعات با موفقیت ذخیره شد.")
    except Exception as e:
        messagebox.showerror("خطا", f"خطا در ذخیره فایل: {e}")

# بارگذاری اولیه
Get_From_File_To_Dic()

# ==================== تابع اصلی طلا فروشی ====================
def Gold_Shop_Page():
    global lock, gold_items, items_list, total_all_orders
    
    # تعریف متغیرهای ویجت به صورت global در تابع
    global e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16
    global c1, b1, b2, t1
    
    def Goto_E2(*args):
        e2.focus()
    
    def Goto_E3(*args):
        e3.focus()
    
    def Goto_E4(*args):
        e4.focus()
    
    def Goto_E5(*args):
        e5.focus()
    
    def Goto_E6(*args):
        e6.focus()
    
    def Goto_E7(*args):
        e7.focus()
    
    def Goto_E8(*args):
        e8.focus()
    
    def Goto_E9(*args):
        e9.focus()
    
    def Goto_E10(*args):
        e10.focus()
    
    def Goto_B1(*args):
        b1.focus()
    
    def Goto_E1(*args):
        e1.focus()

    def Run():
        global total_all_orders
        
        # اعتبارسنجی فیلدها
        if not all_validation():
            return
        
        # دریافت مقادیر
        weight = float(e4.get().replace(",", ""))  # وزن طلا
        karat = float(e5.get())                    # عیار طلا
        gold_price_per_gram = float(e6.get().replace(",", ""))  # قیمت هر گرم طلا
        workmanship_cost = float(e7.get().replace(",", ""))    # هزینه اجرت
        tax_percent = float(e8.get())              # درصد مالیات
        stone_price = float(e9.get().replace(",", ""))  # قیمت سنگ
        quantity = int(e10.get())                  # تعداد سفارش
        
        # محاسبات طلا
        gold_value = weight * gold_price_per_gram * (karat / 24)  # ارزش طلای خام
        total_workmanship = workmanship_cost * quantity           # کل اجرت
        total_stone_price = stone_price * quantity                # کل قیمت سنگ
        subtotal = (gold_value + workmanship_cost + stone_price) * quantity
        tax_amount = subtotal * tax_percent / 100
        final_total = subtotal + tax_amount
        
        # به روز رسانی فیلدهای محاسباتی
        update_calculation_fields(gold_value, total_workmanship, total_stone_price, 
                                 tax_amount, final_total)
        
        # نمایش فاکتور
        show_invoice(weight, karat, gold_price_per_gram, workmanship_cost,
                    tax_percent, stone_price, quantity, gold_value,
                    total_workmanship, total_stone_price, tax_amount, final_total)
    
    def all_validation():
        """اعتبارسنجی همه فیلدها"""
        item_name = e1.get()
        
        if item_name == "":
            messagebox.showwarning("خطا", "لطفاً یک قطعه طلا انتخاب کنید!")
            c1.focus()
            return False
        
        # اعتبارسنجی سایر فیلدها
        fields = [
            (e2, "نوع طلا"),
            (e3, "شماره سریال"),
        ]
        
        for field, name in fields:
            if field.get() == "":
                messagebox.showwarning("خطا", f"لطفاً {name} را وارد کنید!")
                field.focus()
                return False
        
        # اعتبارسنجی اعداد
        validations = [
            (e4, Set_Float, "وزن طلا", 0.1, 1000),
            (e5, Set_Float, "عیار طلا", 8, 24),
            (e6, Set_Float, "قیمت هر گرم طلا", 1000000, 5000000),
            (e7, Set_Float, "هزینه اجرت", 0, 5000000),
            (e8, Set_Float, "مالیات", 0, 20),
            (e9, Set_Float, "قیمت سنگ", 0, 50000000),
            (e10, Set_Int, "تعداد سفارش", 1, 100),
        ]
        
        for field, func, name, min_val, max_val in validations:
            if func(field.get(), min_val, max_val) == -1:
                field.focus()
                return False
        
        # اعتبارسنجی شماره سریال
        serial = e3.get()
        if not serial.isdigit() or len(serial) != 4:
            messagebox.showwarning("خطا", "شماره سریال باید 4 رقم باشد!")
            e3.delete(0, tk.END)
            e3.focus()
            return False
        
        return True
    
    def update_calculation_fields(gold_value, total_workmanship, total_stone_price, 
                                 tax_amount, final_total):
        """به روز رسانی فیلدهای محاسباتی"""
        global total_all_orders
        
        for entry, value in [
            (e11, gold_value),
            (e12, total_workmanship),
            (e13, total_stone_price),
            (e14, tax_amount),
            (e15, final_total)
        ]:
            entry.config(state="normal")
            entry.delete(0, tk.END)
            entry.insert(0, f"{value:,.0f}")
            entry.config(state="readonly")
        
        total_all_orders += final_total
        e16.config(state="normal")
        e16.delete(0, tk.END)
        e16.insert(0, f"{total_all_orders:,.0f}")
        e16.config(state="readonly")
    
    def show_invoice(weight, karat, gold_price_per_gram, workmanship_cost,
                    tax_percent, stone_price, quantity, gold_value,
                    total_workmanship, total_stone_price, tax_amount, final_total):
        """نمایش فاکتور"""
        item_name = e1.get()
        item_type = e2.get()
        serial_num = e3.get()
        
        data = "="*70 + "\n"
        data += f"{'نام قطعه':<25}: {item_name}\n"
        data += f"{'نوع طلا':<25}: {item_type}\n"
        data += f"{'شماره سریال':<25}: {serial_num}\n"
        data += f"{'وزن':<25}: {weight} گرم\n"
        data += f"{'عیار':<25}: {karat}\n"
        data += f"{'قیمت هر گرم طلا':<25}: {gold_price_per_gram:,.0f} تومان\n"
        data += f"{'هزینه اجرت':<25}: {workmanship_cost:,.0f} تومان\n"
        data += f"{'مالیات':<25}: {tax_percent}%\n"
        data += f"{'قیمت سنگ':<25}: {stone_price:,.0f} تومان\n"
        data += f"{'تعداد':<25}: {quantity} عدد\n"
        data += "-"*50 + "\n"
        data += f"{'ارزش طلای خام':<25}: {gold_value:,.0f} تومان\n"
        data += f"{'کل اجرت':<25}: {total_workmanship:,.0f} تومان\n"
        data += f"{'کل قیمت سنگ':<25}: {total_stone_price:,.0f} تومان\n"
        data += f"{'مبلغ مالیات':<25}: {tax_amount:,.0f} تومان\n"
        data += f"{'جمع کل فاکتور':<25}: {final_total:,.0f} تومان\n"
        data += "="*70
        
        q = messagebox.askyesno("تایید سفارش", data)
        if q:
            t1.config(state="normal")
            t1.insert(tk.END, data + "\n\n")
            t1.see(tk.END)
            t1.config(state="disabled")
            clear_input_fields()
        else:
            global total_all_orders
            total_all_orders -= final_total
            e16.config(state="normal")
            e16.delete(0, tk.END)
            e16.insert(0, f"{total_all_orders:,.0f}")
            e16.config(state="readonly")
    
    def clear_input_fields():
        """پاک کردن فیلدهای ورودی"""
        fields = [e10]
        for field in fields:
            field.delete(0, tk.END)
        e10.focus()
    
    def Load(*args):
        """بارگذاری اطلاعات طلای انتخابی"""
        enable_input_fields()
        
        key = c1.get()
        if key not in gold_items:
            return
        
        values = gold_items[key]
        
        e1.delete(0, tk.END)
        e1.insert(0, key)
        
        # تعیین نوع طلا بر اساس نام
        item_type = "بدون سنگ"
        if "الماس" in key or "یاقوت" in key or "مروارید" in key:
            item_type = "با سنگ قیمتی"
        elif "عروس" in key:
            item_type = "طلا عروس"
        
        e2.delete(0, tk.END)
        e2.insert(0, item_type)
        
        e3.delete(0, tk.END)
        e3.insert(0, values[6])
        
        e4.delete(0, tk.END)
        e4.insert(0, f"{values[0]:,}")
        
        e5.delete(0, tk.END)
        e5.insert(0, str(values[1]))
        
        e6.delete(0, tk.END)
        e6.insert(0, f"{values[2]:,}")
        
        e7.delete(0, tk.END)
        e7.insert(0, f"{values[3]:,}")
        
        e8.delete(0, tk.END)
        e8.insert(0, str(values[4]))
        
        e9.delete(0, tk.END)
        e9.insert(0, f"{values[5]:,}")
        
        disable_input_fields()
        e10.focus()
    
    def enable_input_fields():
        """فعال کردن فیلدهای ورودی"""
        for field in [e1, e2, e3, e4, e5, e6, e7, e8, e9]:
            field.config(state="normal", bg="white")
    
    def disable_input_fields():
        """غیرفعال کردن فیلدهای ورودی"""
        for field in [e1, e2, e3, e4, e5, e6, e7, e8, e9]:
            field.config(state="readonly", bg="#f0f0f0")
    
    def Add_Gold_Item():
        global lock, gold_items, items_list
        
        if lock == "on":
            # شروع حالت افزودن طلای جدید
            lock = "off"
            enable_input_fields()
            c1.config(state="disabled")
            b1.config(state="disabled")
            b2.config(text="ثبت طلای جدید")
            
            # پاک کردن فیلدها
            for field in [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]:
                field.delete(0, tk.END)
            
            # تغییر رنگ پس زمینه برای نشان دادن حالت ویرایش
            for field in [e1, e2, e3, e4, e5, e6, e7, e8, e9]:
                field.config(bg="#FFF3CD")
            
            e1.focus()
        else:
            # ثبت طلای جدید
            if not validate_new_gold_item():
                return
            
            item_name = e1.get()
            item_type = e2.get()
            serial = e3.get()
            weight = float(e4.get().replace(",", ""))
            karat = float(e5.get())
            gold_price = float(e6.get().replace(",", ""))
            workmanship = float(e7.get().replace(",", ""))
            tax = float(e8.get())
            stone_price = float(e9.get().replace(",", ""))
            
            gold_items[item_name] = [weight, karat, gold_price, workmanship, 
                                    tax, stone_price, serial]
            items_list.append(item_name)
            c1["values"] = sorted(items_list)
            
            Save_To_File()
            
            messagebox.showinfo("تایید", "طلای جدید با موفقیت ثبت شد!")
            
            # بازگشت به حالت عادی
            lock = "on"
            c1.config(state="normal")
            b1.config(state="normal")
            b2.config(text="افزودن طلای جدید")
            disable_input_fields()
            clear_input_fields()
    
    def validate_new_gold_item():
        """اعتبارسنجی طلای جدید"""
        item_name = e1.get()
        s = Set_Itemname(item_name)
        if s == -1:
            e1.focus()
            return False
        
        if item_name in gold_items:
            messagebox.showwarning("خطا", "این طلا قبلاً ثبت شده است!")
            e1.focus()
            return False
        
        # اعتبارسنجی سایر فیلدها
        if not all_validation():
            return False
        
        return True
    
    def reset_total():
        """بازنشانی مجموع سفارشات"""
        global total_all_orders
        if messagebox.askyesno("تایید", "آیا مطمئن هستید که می‌خواهید مجموع سفارشات را صفر کنید؟"):
            total_all_orders = 0
            e16.config(state="normal")
            e16.delete(0, tk.END)
            e16.insert(0, "0")
            e16.config(state="readonly")
    
    def clear_invoice():
        """پاک کردن ناحیه فاکتورها"""
        if messagebox.askyesno("تایید", "آیا مطمئن هستید که می‌خواهید لیست فاکتورها را پاک کنید؟"):
            t1.config(state="normal")
            t1.delete(1.0, tk.END)
            t1.config(state="disabled")
    
    # ==================== ایجاد پنجره اصلی ====================
    p1 = tk.Tk()
    p1.geometry("1200x800")
    p1.title("طلا فروشی - سیستم مدیریت فروش طلا")
    p1.config(bg="#FFF8DC")
    p1.resizable(True, True)
    
    # تنظیمات راست‌چین
    p1.option_add('*Font', 'Tahoma 11')
    p1.option_add('*justify', 'right')
    p1.option_add('*Entry.Justify', 'right')
    p1.option_add('*Combobox*justify', 'right')
    p1.option_add('*Label.Justify', 'right')
    
    # ایجاد فریم‌های مختلف
    main_frame = tk.Frame(p1, bg="#FFF8DC")
    main_frame.pack(fill="both", expand=True, padx=15, pady=15)
    
    # فریم ورودی اطلاعات طلا
    input_frame = tk.LabelFrame(main_frame, text="مشخصات طلا", bg="#FFFFFF", 
                                 font=("Tahoma", 11, "bold"), padx=15, pady=15)
    input_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
    
    # فریم محاسبات
    calc_frame = tk.LabelFrame(main_frame, text="محاسبات مالی", bg="#FFFFFF",
                                font=("Tahoma", 11, "bold"), padx=15, pady=15)
    calc_frame.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
    
    # فریم راهنما و کنترل
    control_frame = tk.LabelFrame(main_frame, text="کنترل و راهنما", bg="#FFFFFF",
                                   font=("Tahoma", 11, "bold"), padx=15, pady=15)
    control_frame.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)
    
    # فریم فاکتورها
    invoice_frame = tk.LabelFrame(main_frame, text="فاکتورهای فروش", bg="#FFFFFF",
                                   font=("Tahoma", 11, "bold"), padx=15, pady=15)
    invoice_frame.grid(row=1, column=0, columnspan=3, sticky="nsew", padx=5, pady=5)
    
    # تنظیم وزن ردیف‌ها و ستون‌ها
    main_frame.grid_rowconfigure(1, weight=1)
    main_frame.grid_columnconfigure(0, weight=1)
    main_frame.grid_columnconfigure(1, weight=1)
    main_frame.grid_columnconfigure(2, weight=1)
    
    # ==================== بخش ورودی اطلاعات طلا ====================
    row = 0
    
    # لیست طلاها
    tk.Label(input_frame, text="انتخاب طلا:", bg="#FFFFFF", anchor="e").grid(row=row, column=0, sticky="e", pady=5)
    c1 = ttk.Combobox(input_frame, width=28, justify="right")
    c1.grid(row=row, column=1, pady=5, padx=5)
    c1.set("انتخاب کنید")
    c1["values"] = sorted(items_list)
    c1.bind("<<ComboboxSelected>>", Load)
    row += 1
    
    # فیلدهای ورودی طلا - با تعریف متغیرها
    e1 = tk.Entry(input_frame, width=28, justify="right")
    e2 = tk.Entry(input_frame, width=28, justify="right")
    e3 = tk.Entry(input_frame, width=28, justify="right")
    e4 = tk.Entry(input_frame, width=28, justify="right")
    e5 = tk.Entry(input_frame, width=28, justify="right")
    e6 = tk.Entry(input_frame, width=28, justify="right")
    e7 = tk.Entry(input_frame, width=28, justify="right")
    e8 = tk.Entry(input_frame, width=28, justify="right")
    e9 = tk.Entry(input_frame, width=28, justify="right")
    e10 = tk.Entry(input_frame, width=28, justify="right")
    
    fields = [
        ("نام قطعه طلا:", e1),
        ("نوع طلا:", e2),
        ("شماره سریال:", e3),
        ("وزن (گرم):", e4),
        ("عیار (8-24):", e5),
        ("قیمت هر گرم طلا:", e6),
        ("هزینه اجرت:", e7),
        ("مالیات (%):", e8),
        ("قیمت سنگ:", e9),
        ("تعداد سفارش:", e10),
    ]
    
    for label_text, entry in fields:
        tk.Label(input_frame, text=label_text, bg="#FFFFFF", anchor="e").grid(row=row, column=0, sticky="e", pady=3)
        entry.grid(row=row, column=1, pady=3, padx=5)
        row += 1
    
    # دکمه محاسبه
    b1 = tk.Button(input_frame, text="محاسبه فاکتور", width=25, bg="#D4AF37", fg="black", 
                    font=("Tahoma", 10, "bold"), command=Run)
    b1.grid(row=row, column=0, columnspan=2, pady=15)
    
    # اتصال کلید Enter
    e1.bind("<Return>", Goto_E2)
    e2.bind("<Return>", Goto_E3)
    e3.bind("<Return>", Goto_E4)
    e4.bind("<Return>", Goto_E5)
    e5.bind("<Return>", Goto_E6)
    e6.bind("<Return>", Goto_E7)
    e7.bind("<Return>", Goto_E8)
    e8.bind("<Return>", Goto_E9)
    e9.bind("<Return>", Goto_E10)
    e10.bind("<Return>", Goto_B1)
    e10.bind("<Return>", lambda x: Run())
    b1.bind("<Return>", Goto_E1)
    
    # ==================== بخش محاسبات مالی ====================
    row = 0
    
    # تعریف متغیرهای محاسباتی
    e11 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", bg="#FFE4B5")
    e12 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", bg="#FFE4B5")
    e13 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", bg="#FFE4B5")
    e14 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", bg="#FFE4B5")
    e15 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", bg="#FFD700")
    
    calc_fields = [
        ("ارزش طلای خام:", e11),
        ("کل اجرت:", e12),
        ("کل قیمت سنگ:", e13),
        ("مبلغ مالیات:", e14),
        ("جمع کل فاکتور:", e15),
    ]
    
    for label_text, entry in calc_fields:
        tk.Label(calc_frame, text=label_text, bg="#FFFFFF", anchor="e").grid(row=row, column=0, sticky="e", pady=3)
        entry.grid(row=row, column=1, pady=3, padx=5)
        row += 1
    
    # مجموع کل سفارشات
    tk.Label(calc_frame, text="مجموع کل فروش:", bg="#FFFFFF", anchor="e",
              font=("Tahoma", 10, "bold")).grid(row=row, column=0, sticky="e", pady=5)
    e16 = tk.Entry(calc_frame, width=22, state="readonly", justify="right", 
                    bg="#FFA500", font=("Tahoma", 10, "bold"))
    e16.grid(row=row, column=1, pady=5, padx=5)
    e16.insert(0, "0")
    row += 1
    
    # دکمه بازنشانی مجموع
    reset_btn = tk.Button(calc_frame, text="صفر کردن مجموع", width=18, 
                           bg="#8B0000", fg="white", font=("Tahoma", 9), command=reset_total)
    reset_btn.grid(row=row, column=0, columnspan=2, pady=10)
    
    # ==================== بخش کنترل و راهنما ====================
    row = 0
    
    # دکمه‌های کنترل
    b2 = tk.Button(control_frame, text="افزودن طلای جدید", width=22, 
                    bg="#D4AF37", fg="black", font=("Tahoma", 10, "bold"), command=Add_Gold_Item)
    b2.grid(row=row, column=0, columnspan=2, pady=5)
    row += 1
    
    # حذف دکمه به‌روزرسانی قیمت طلا
    
    save_btn = tk.Button(control_frame, text="ذخیره اطلاعات", width=22, 
                          bg="#1E90FF", fg="white", font=("Tahoma", 10), command=Save_To_File)
    save_btn.grid(row=row, column=0, columnspan=2, pady=5)
    row += 1
    
    clear_invoice_btn = tk.Button(control_frame, text="پاک کردن فاکتورها", width=22,
                                   bg="#696969", fg="white", font=("Tahoma", 10), command=clear_invoice)
    clear_invoice_btn.grid(row=row, column=0, columnspan=2, pady=5)
    row += 1
    
    # راهنما - حذف نکته مربوط به به‌روزرسانی قیمت
    tk.Label(control_frame, text="راهنمای سیستم:", bg="#FFFFFF", anchor="e",
              font=("Tahoma", 10, "bold")).grid(row=row, column=0, columnspan=2, sticky="e", pady=10)
    row += 1
    
    tips = [
        "• عیار طلا: 8 تا 24",
        "• وزن طلا: 0.1 تا 1000 گرم",
        "• مالیات: 0 تا 20 درصد",
        "• شماره سریال: 4 رقم",
        "• تعداد: 1 تا 100 عدد",
        "• با زدن Enter بین فیلدها حرکت کنید",
        "• هزینه اجرت برای کارهای سفارشی",
    ]
    
    for tip in tips:
        tk.Label(control_frame, text=tip, bg="#FFFFFF", anchor="e", 
                  font=("Tahoma", 9)).grid(row=row, column=0, columnspan=2, sticky="e", pady=2)
        row += 1
    
    # اطلاعات فایل
    tk.Label(control_frame, text=f"فایل ذخیره: {fn}", bg="#FFFFFF", 
              fg="green", font=("Tahoma", 9, "italic")).grid(row=row, column=0, columnspan=2, pady=15)
    
    # ==================== بخش فاکتورها ====================
    # ایجاد اسکرول‌بار برای فاکتورها
    scrollbar = tk.Scrollbar(invoice_frame, orient="vertical")
    scrollbar.pack(side="left", fill="y")
    
    t1 = tk.Text(invoice_frame, width=135, height=15, bg="#FAFAD2", 
                  font=("Courier New", 10), yscrollcommand=scrollbar.set, wrap="word")
    t1.pack(side="right", fill="both", expand=True)
    scrollbar.config(command=t1.yview)
    t1.config(state="disabled")
    
    # ==================== تنظیم اولیه ====================
    # غیرفعال کردن فیلدهای ورودی
    disable_input_fields()
    
    # تنظیم فوکوس اولیه
    c1.focus()
    
    # اجرای برنامه
    p1.mainloop()

# اجرای برنامه
if __name__ == "__main__":
    Gold_Shop_Page()