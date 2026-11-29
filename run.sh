#!/data/data/com.termux/files/usr/bin/bash

clear
echo "===================================================="
echo "   СИСТЕМА УПРАВЛЕНИЯ ЭЛЕКТРОБУСАМИ: КУБкод 25^3    "
echo "===================================================="
echo "Выберите режим работы:"
echo "  1) Одиночный тест стабилизации (5 бортов)"
echo "  2) LIVE-телеметрия в реальном времени (45 бортов)"
echo "  3) Проверить статус Git-сборки"
echo "  0) Выход"
echo "----------------------------------------------------"
read -p "Ваш выбор [0-3]: " choice

case $choice in
    1)
        python src/cubecode_core.py
        ;;
    2)
        python src/cubecode_live.py
        ;;
    3)
        git status
        git log --oneline -n 5
        ;;
    0)
        echo "Выход из системы."
        exit 0
        ;;
    *)
        echo "Неверный ввод. Запуск LIVE-режима по умолчанию..."
        sleep 1
        python src/cubecode_live.py
        ;;
esac
