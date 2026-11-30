// Generate zero/one exceptional transition by fixing its position first.
// The outcome check tests blocking pairs directly for every retained table.
#include <algorithm>
#include <cassert>
#include <iostream>
#include "blocking_pairs.hpp"

struct Scan {
    Table table{};
    Row used{};
    int special, tables=0, best=0, ties=0;
    explicit Scan(int pos):special(pos){
        for(int x=0;x<8;x++){table[0][x]=x; used[x]=1<<x;}
    }
    void accept(int r){
        for(int i=0;i<8;i++) used[i]^=1<<table[r][i];
        rank(r+1);
        for(int i=0;i<8;i++) used[i]^=1<<table[r][i];
    }
    void pairs(int r,int free){
        if(!free){accept(r);return;}
        int x=__builtin_ctz(free);
        free^=1<<x;
        for(int opts=free;opts;opts&=opts-1){
            int y=__builtin_ctz(opts),a=table[r-1][x],b=table[r-1][y];
            if(x==0 && b!=r) continue;
            if((used[x]&(1<<b)) || (used[y]&(1<<a))) continue;
            table[r][x]=b; table[r][y]=a;
            pairs(r,free^(1<<y));
        }
    }
    void general(int r,int x,int available){
        if(x==8){
            Row inv{};
            for(int i=0;i<8;i++) inv[table[r-1][i]]=i;
            for(int i=0;i<8;i++)
                if(inv[table[r][inv[table[r][i]]]]!=i){accept(r);return;}
            return;
        }
        int opts=available & ~used[x];
        if(!x) opts &= 1<<r;
        for(;opts;opts&=opts-1){
            int y=__builtin_ctz(opts);
            table[r][x]=y;
            general(r,x+1,available^(1<<y));
        }
    }
    void rank(int r){
        if(r==8){
            Row free; free.fill(255);
            int n=Audit(table).assignments(0,free); ++tables;
            if(n>best){best=n;ties=0;}
            if(n==best) ++ties;
        } else if(r==special) general(r,0,255);
        else pairs(r,255);
    }
};
int main(){
    for(int pos=0;pos<=7;pos++){
        Scan scan(pos); scan.rank(1);
        std::cout<<pos<<" "<<scan.tables<<" "<<scan.best<<" "<<scan.ties<<std::endl;
    }
}
