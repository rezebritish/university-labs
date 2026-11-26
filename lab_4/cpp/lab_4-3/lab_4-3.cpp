#include <iostream>
#include <string>
#include <clocale>

using namespace std;

int main()
{
    setlocale(LC_ALL, "");

    wstring str;
    wcout << L"Введите слово:" << "\n";

    if (!(wcin >> str)) {
        wcout << L"Ошибка ввода" << "\n";
        return 0;
    }

    int left = 0;
    int right = str.length() - 1;

    bool polindrom = true;

    while (left < right && polindrom) {
        if (str[left] != str[right]) {
            polindrom = false;
        }
        left++;
        right--;
    }

    wcout << L"Is polindrom: " << ((polindrom) ? L"Yes" : L"No") << "\n";

    return 0;
}