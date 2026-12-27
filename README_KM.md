# Chinese → Khmer AI Video Translator V2.1 (Cloud Edition)

## សម្រាប់អ្នកប្រើ Android តែប៉ុណ្ណោះ
- មិនចាំបាច់ដំឡើង Python ឬដំណើរការ Server នៅលើទូរស័ព្ទទេ។
- ត្រូវ Deploy Backend ទៅ Cloud Server មួយ ហើយបើក Web App តាម HTTPS។
- កុំបើក HTML តាម `content://` ឬ `file://` ដើម្បីប្រើ API។

## មុខងារដែលមានក្នុង V2.1
- កំណត់ Backend URL និងចងចាំ URL នៅក្នុង Browser។
- Test Server Connection និងស្ថានភាព Online/Offline។
- ជ្រើសវីដេអូពី Android Gallery/Files និង Upload Progress។
- Upload API, Job ID និង endpoint សម្រាប់ពិនិត្យ Job។
- កំណត់សំឡេង male/female, Drama, original audio និង subtitle។

## Deploy Backend
1. Upload project ទៅ GitHub repository។
2. បង្កើត Web Service ពី repository នៅ Render ឬ cloud host ដែលគាំទ្រ Docker។
3. ប្រើ Dockerfile ដែលមានក្នុង project។
4. បន្ទាប់ពី deploy សាកល្បង `https://YOUR-SERVICE/api/health`។
5. Host `frontend/index.html` ជា static site តាម HTTPS (ឧ. GitHub Pages)។
6. បើក Web App លើ Android ហើយបញ្ចូល Backend URL នៅផ្នែក Cloud Server។

## ស្ថានភាពសំខាន់
នេះជា Cloud-ready V2.1 starter: server health, upload និង job registry ដំណើរការបាន។ វាមិនទាន់ធ្វើ Chinese ASR, diarization, Khmer translation, Khmer TTS ឬ MP4 rendering ទេ។ ត្រូវបន្ថែម AI worker និងជ្រើស Provider/Model ដែលគាំទ្រភាសាខ្មែរ។ API health នឹងបង្ហាញ `ai_pipeline_configured: false` រហូតដល់ការភ្ជាប់នោះរួច។

## ចំណាំមុនប្រើជាសាធារណៈ
- Render free instances អាច sleep និងមាន storage បណ្តោះអាសន្ន; កុំរក្សាវីដេអូសំខាន់នៅលើ local disk របស់ instance។ ប្រើ persistent/object storage សម្រាប់ការប្រើប្រាស់ពិត។
- កំណត់ CORS ឱ្យត្រឹមត្រូវ, authentication, rate limits, HTTPS, file cleanup និងការការពារឯកសារឯកជន។
- API keys ត្រូវរក្សានៅ Backend environment variables មិនត្រូវដាក់ក្នុង HTML/Browser។
- កុំ upload វីដេអូឯកជន ឬមានសិទ្ធិអ្នកដទៃទៅសេវាដែលអ្នកមិនទុកចិត្ត។
