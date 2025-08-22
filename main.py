from functions import *


if __name__ == "__main__":
    init_db()
    add_update_at_column()
    print(create_task('сделать домашку', 4))
    print(create_task('помыть посуду', 3))
    print(create_task('поиграть в компьютер', 2))

    print(list_tasks())