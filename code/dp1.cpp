// DP1: EGF coefficients c_n(L)=f_L(n)/n! over cycle lengths.
// Order L encoded in uint64: for each prime p<=200 a unary field of
// width max exponent e_p (bit j set iff exponent>j); lcm = bitwise OR.
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):200;
 vector<int> primes; vector<int> width; vector<int> offset;
 vector<bool> comp(N+1,false);
 for(int i=2;i<=N;i++){ if(!comp[i]){primes.push_back(i); int w=0; long long v=i; while(v<=N){w++; if(v> N/i) break; v*=i;} width.push_back(w);} for(int p:primes){ if(i*p>N)break; comp[i*p]=true; if(i%p==0)break; } }
 int off=0; for(size_t i=0;i<primes.size();i++){offset.push_back(off); off+=width[i];}
 fprintf(stderr,"primes=%zu bits=%d\n",primes.size(),off);
 auto code_of=[&](int l){ uint64_t c=0; int x=l; for(size_t i=0;i<primes.size()&&x>1;i++){int e=0; while(x%primes[i]==0){x/=primes[i];e++;} if(e) c|= (( (1ULL<<e)-1) << offset[i]); } return c; };
 vector<uint64_t> code(N+1); for(int l=1;l<=N;l++) code[l]=code_of(l);
 vector<unordered_map<uint64_t,long double>> dp(N+1);
 dp[0].reserve(1024); dp[0][0]=1.0L;
 vector<long double> fact(N+1,1); for(int i=1;i<=N;i++) fact[i]=fact[i-1]*i;
 int rev=argc>2?atoi(argv[2]):0;
 for(int li=1;li<=N;li++){ int l=rev?(li==1?1:N+2-li):li; // reverse: 1,200,199,...,2
   // in-place, used descending: targets > used already processed as sources
   for(int used=N-l; used>=0; --used){
     if(dp[used].empty()) continue;
     // snapshot source entries (dp[used] not yet updated this round, but
     // inserting into other maps only; still copy to be safe vs rehash refs)
     vector<pair<uint64_t,long double>> src(dp[used].begin(), dp[used].end());
     for(int m=1; used+m*l<=N; m++){
       long double f=1.0L/(fact[m]*powl((long double)l,m));
       auto &tgt=dp[used+m*l];
       if(tgt.empty()) tgt.reserve(src.size()*2);
       for(auto &kv: src){ tgt[kv.first|code[l]] += kv.second*f; }
     }
   }
   size_t tot=0; for(auto&d:dp) tot+=d.size();
   fprintf(stderr,"l=%d states=%zu\n",l,tot);
 }
 // output top 5 per n, code as uint64, prob q=n! c
 cout.setf(ios::scientific); cout<<setprecision(18);
 for(int n=1;n<=N;n++){
   vector<pair<long double,uint64_t>> v; v.reserve(dp[n].size());
   for(auto&kv:dp[n]) v.push_back({kv.second,kv.first});
   partial_sort(v.begin(), v.begin()+min<size_t>(5,v.size()), v.end(), greater<>());
   cout<<n<<" "<<dp[n].size();
   for(int i=0;i<min<size_t>(5,v.size());i++) cout<<" "<<v[i].second<<" "<<(double)v[i].first;
   cout<<"\n";
 }
 return 0;
}
