// node build.js : writes ../brand-sheet.html and ../logos/*.svg from data.json, lib.js and page.html
const fs=require('fs'),path=require('path');process.chdir(__dirname);
const raw=fs.readFileSync('data.json','utf8'),lib=fs.readFileSync('lib.js','utf8');
fs.writeFileSync('../brand-sheet.html',fs.readFileSync('page.html','utf8').replace('/*DATA*/',()=>raw).replace('/*LIB*/',()=>lib));
const L=new Function('DATA',lib+';return{symbol,word,lockup,stacked,icon}')(JSON.parse(raw));
const G='#003f47',A='#ffc20e',K='#000000',W='#ffffff',o=(n,s)=>fs.writeFileSync('../logos/'+n+'.svg',s);
fs.mkdirSync('../logos',{recursive:true});
o('symbol-peacock',L.symbol('kolam',G,G));o('symbol-black',L.symbol('kolam',K,K));o('symbol-white',L.symbol('kolam',W,W));o('symbol-small-black',L.symbol('kolam',K,K,'small'));o('symbol-heritage',L.symbol('kolam',G,A,'heritage'));
o('wordmark-black',L.word('anek',K));o('lockup-peacock',L.lockup('kolam','anek',G,G));o('lockup-black',L.lockup('kolam','anek',K,K));o('lockup-white',L.lockup('kolam','anek',W,W));o('stacked-peacock',L.stacked('kolam','anek',G,G));
o('app-icon',L.icon('kolam',G,W,A));o('favicon',L.icon('kolam',G,W,A,'small'));
o('option-palm-leaf-black',L.symbol('olai',K,K));o('option-annam-black',L.symbol('annam',K,K));
