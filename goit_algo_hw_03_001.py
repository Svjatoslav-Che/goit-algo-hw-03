import os
import shutil
import argparse

# Використання:
    # створить папку з відсортованим у корінь де знаходиться ʼgoit_algo_hw_03_001.pyʼ:
    # python goit_algo_hw_03_001.py /source_dir

    # створить папку з відсортованим куди буде вказано другий шлях:
    # python goit_algo_hw_03_001.py /source_dir /dest_dir
    
    # допомога:
    # python goit_algo_hw_03_001.py -h

def parse_arguments():
    # Парсинг аргументів командного рядка
    parser = argparse.ArgumentParser(
        description='Рекурсивне копіювання та сортування файлів за розширеннями'
    )
    parser.add_argument(
        'source_dir',
        help='Шлях до вихідної директорії'
    )
    parser.add_argument(
        'dest_dir',
        nargs='?',
        default='dist',
        help='Шлях до директорії призначення (за замовчуванням: dist)'
    )
    return parser.parse_args()

def get_subdirectory_name(extension):
    """Отримання назви піддиректорії з розширення"""
    if not extension:
        return "без_розширення"
    
    # Видаляємо крапку та приводимо до нижнього регістру
    clean_ext = extension.lstrip('.').lower()
    
    # Замінюємо небезпечні символи
    safe_name = ''.join(c if c.isalnum() else '_' for c in clean_ext)
    
    return safe_name if safe_name else "інші"

def copy_file_to_sorted_dir(source_file, dest_root, extension):
    """3. Копіювання файлу у відсортовану піддиректорію"""
    try:
        # Створення назви піддиректорії
        subdir_name = get_subdirectory_name(extension)
        subdir_path = os.path.join(dest_root, subdir_name)
        
        # Створення директорії, якщо не існує
        os.makedirs(subdir_path, exist_ok=True)
        
        # Формування шляху призначення
        dest_path = os.path.join(subdir_path, os.path.basename(source_file))
        
        # Копіювання файлу
        shutil.copy2(source_file, dest_path)
        return True
        
    except PermissionError:
        print(f"Помилка доступу: {source_file}")
        return False
    except Exception as e:
        print(f"Помилка при копіюванні {source_file}: {e}")
        return False

def recursive_process_directory(source_dir, dest_dir, stats):
    # Рекурсивне читання директорій
    try:
        # Перевірка існування директорії
        if not os.path.exists(source_dir):
            print(f"Директорія не існує: {source_dir}")
            return
        
        # Перебір всіх елементів у директорії
        for item in os.listdir(source_dir):
            item_path = os.path.join(source_dir, item)
            
            try:
                # Перевірка, чи це директорія
                if os.path.isdir(item_path):
                    # Рекурсивний виклик для піддиректорії
                    stats['directories_processed'] += 1
                    recursive_process_directory(item_path, dest_dir, stats)
                
                # Перевірка, чи це файл
                elif os.path.isfile(item_path):
                    # Обробка файлу для копіювання
                    stats['files_found'] += 1
                    extension = os.path.splitext(item)[1]
                    
                    if copy_file_to_sorted_dir(item_path, dest_dir, extension):
                        stats['files_copied'] += 1
                    else:
                        stats['files_failed'] += 1
                        
            except PermissionError:
                print(f"Доступ заборонено: {item_path}")
                stats['access_denied'] += 1
            except Exception as e:
                print(f"Помилка обробки {item_path}: {e}")
                stats['errors'] += 1
                
    except Exception as e:
        print(f"Критична помилка в {source_dir}: {e}")
        stats['errors'] += 1

def main():
    # Головна функція
    # Парсинг аргументів
    args = parse_arguments()
    
    source_path = os.path.abspath(args.source_dir)
    dest_path = os.path.abspath(args.dest_dir)
    
    # Перевірка вихідної директорії
    if not os.path.exists(source_path):
        print(f"Помилка: Вихідна директорія не існує: {source_path}")
        return
    
    if not os.path.isdir(source_path):
        print(f"Помилка: Вихідний шлях не є директорією: {source_path}")
        return
    
    print(f"Вихідна директорія: {source_path}")
    print(f"Цільова директорія: {dest_path}")
    
    # Ініціалізація статистики
    stats = {
        'files_found': 0,
        'files_copied': 0,
        'files_failed': 0,
        'directories_processed': 0,
        'access_denied': 0,
        'errors': 0
    }
    
    # 2. Рекурсивна обробка директорії
    print("\nПочаток обробки...")
    recursive_process_directory(source_path, dest_path, stats)
    
    # 5. Виведення результатів
    print("\n" + "="*50)
    print("РЕЗУЛЬТАТИ:")
    print("="*50)
    print(f"Оброблено директорій: {stats['directories_processed']}")
    print(f"Знайдено файлів: {stats['files_found']}")
    print(f"Успішно скопійовано: {stats['files_copied']}")
    print(f"Не вдалося скопіювати: {stats['files_failed']}")
    
    if stats['files_found'] > 0:
        success_rate = (stats['files_copied'] / stats['files_found']) * 100
        print(f"Успішність: {success_rate:.1f}%")
    
    print(f"\nУсі файли відсортовані в: {dest_path}")
    print("Структура за розширеннями:")
    
    # Показати створені піддиректорії
    if os.path.exists(dest_path):
        for item in sorted(os.listdir(dest_path)):
            item_path = os.path.join(dest_path, item)
            if os.path.isdir(item_path):
                file_count = len([f for f in os.listdir(item_path) 
                                if os.path.isfile(os.path.join(item_path, f))])
                print(f"  {item}/ - {file_count} файлів")

if __name__ == "__main__":
    main()