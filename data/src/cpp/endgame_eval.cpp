#include <iostream>
#include <string>

int cp_value(char p) {
    switch (p) {
        case 'Q': return 900; case 'q': return -900;
        case 'R': return 500; case 'r': return -500;
        case 'B': return 330; case 'b': return -330;
        case 'N': return 320; case 'n': return -320;
        case 'P': return 100; case 'p': return -100;
        default: return 0;
    }
}

int main() {
    std::string board = "8/5k2/8/4R3/8/8/4K3/8";
    int total = 0;
    for (char c : board) total += cp_value(c);
    std::cout << "Endgame balance (cp): " << total << "\n";
    return 0;
}
