#include <iostream>
#include <string>
#include <algorithm>

using namespace std;


int main()
{
	setlocale(LC_ALL, "");

	wstring str;

	wcout << L"Введите слово/предложение:" << "\n";

	getline(wcin, str);

	reverse(str.begin(), str.end());

	wcout << str << "\n";

    return 0;
}

