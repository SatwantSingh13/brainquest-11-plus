// Export the canonical installed bank in the API's mapped format. Draft state remains unchanged.
import {mkdirSync,writeFileSync} from 'node:fs';import {bank,validationSummary} from '../src/bank.mjs';
mkdirSync('data',{recursive:true});
writeFileSync('data/api-import-v1.json',JSON.stringify(bank.map(q=>({...q,validation:'draft'})),null,2));
console.log('Exported '+bank.length+' draft records; '+validationSummary.publication_approved+' production-approved.');
