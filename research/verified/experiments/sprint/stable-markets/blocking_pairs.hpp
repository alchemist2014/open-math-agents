#pragma once
#include <array>
using Row = std::array<int,8>;
using Table = std::array<Row,8>;
struct Audit{
    int rank[8][8]{}, allowed[8][8][8]{};
    explicit Audit(const Table& table){
        for(int r=0;r<8;r++) for(int x=0;x<8;x++) rank[x][table[r][x]]=r;
        for(int x=0;x<8;x++) for(int i=0;i<8;i++) for(int y=x+1;y<8;y++){
            int m=0;
            for(int j=0;j<8;j++){
                bool xy=rank[x][j]<rank[x][i] && rank[x][j]>rank[y][j];
                bool yx=rank[y][i]<rank[y][j] && rank[y][i]>rank[x][i];
                if(i!=j && !xy && !yx) m |= 1<<j;
            }
            allowed[x][i][y]=m;
        }
    }
    int assignments(int x,Row choices) const{
        if(x==8) return 1;
        int count=0;
        for(int opts=choices[x];opts;opts&=opts-1){
            int i=__builtin_ctz(opts);
            Row next=choices;
            bool ok=true;
            for(int y=x+1;y<8;y++){
                next[y] &= allowed[x][i][y];
                if(!next[y]){ok=false;break;}
            }
            if(ok) count+=assignments(x+1,next);
        }
        return count;
    }
};
