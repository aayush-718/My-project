#pragma once
#include <ncurses.h>
#include <cstdlib>
using namespace std;

const static int maxsize = 50;

class snake {
private:
    size_t l = 5;
    int snakeX[maxsize];
    int snakeY[maxsize];
    WINDOW *win;
    bool isRunning = true;
    int x = 10;
    int y = 10;
    int seed[200];

public:
    snake() {};

    void initBox() {
        initscr();
        noecho();
        curs_set(0);
       
        box(stdscr, 0, 0);
        refresh();
	getch();
	mvprintw(LINES/2, COLS/2, "Press any key to start the game");

    }

    void initSnake(size_t length) {
        l = length;
        nodelay(stdscr, true);

        while (isRunning) {
            int ch = getch();
            switch (ch) {
                case 'w': y--; break;
                case 's': y++; break;
                case 'a': x--; break;
                case 'd': x++; break;
                case 'q': isRunning = false; break;
            }
	                for (int i = 0; i < l; i++) {
                mvwprintw(stdscr, snakeY[i], snakeX[i], " ");
            }
            refresh();

	    

            // Shift array: segments move to position of segment in front
            for (int i = l - 1; i > 0; i--) {
                snakeX[i] = snakeX[i - 1];
                snakeY[i] = snakeY[i - 1];
            }
	    

            snakeX[0] = x;
            snakeY[0]=y;
            
            for (int i = 0; i < l; i++) {
                mvwprintw(stdscr, snakeY[i], snakeX[i], "O");
            }
            refresh();

            napms(120); 
        }
        endwin();

    }

    void renderfruit(){
	   mvprintw(2+rand()%182 ,2+rand()%41,"o");
	   refresh();
    }














};
