// Brute stability means no two assigned edges admit a profitable crossing.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include "blocking_pairs.hpp"
int product(int g,int a,int b){
    if(g==0) return (a+b)%8;
    if(g==1) return ((a+b)&3) | ((a^b)&4);
    if(g==2) return a^b;
    int i=a&3, j=b&3, s=a>>2, t=b>>2;
    return ((i+(s ? 4-j:j)+(g==4 && s && t ? 2:0))&3) | ((s^t)<<2);
}
int main(){
    for(int g=0;g<5;g++){
        Row order{0,1,2,3,4,5,6,7}, choices;
        choices.fill(255);
        int maximum=0, ties=0, trials=0;
        do {
            Table factors{};
            for(int r=0;r<8;r++) for(int x=0;x<8;x++) factors[r][x]=product(g,x,order[r]);
            int count=Audit(factors).assignments(0,choices);
            if(count>maximum){ maximum=count; ties=0;}
            if(count==maximum) ++ties;
            ++trials;
        } while(std::next_permutation(order.begin()+1,order.end()));
        std::cout<<"group="<<g<<" orders="<<trials<<" max="<<maximum<<" ties="<<ties<<std::endl;
    }
}
