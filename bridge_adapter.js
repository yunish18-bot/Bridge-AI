'use strict';
/* Thin bridge: Python drives the experiments; this calls the REAL browser AI engine. */
const E = require('./engine.js');
const D = require('./data.js');
let input='';
process.stdin.setEncoding('utf8');
process.stdin.on('data', chunk=>input+=chunk);
process.stdin.on('end',()=>{
  try {
    const cases=JSON.parse(input);
    function exactLabelBaseline(text){
      const t=text.toLowerCase();
      return D.SKILLS.filter(s=>t.includes(s.label.toLowerCase())).map(s=>s.id);
    }
    function keywordBaseline(question){
      const words=new Set(E.tokens(question));
      let best=null,bestCount=0;
      D.KNOWLEDGE.forEach(k=>{
        const bag=new Set(E.tokens([k.title,k.terms,...k.prompts].join(' ')));
        const count=[...words].filter(w=>bag.has(w)).length;
        if(count>bestCount){bestCount=count;best=k.title;}
      });
      return best;
    }
    const skill=cases.extraction_cases.map(c=>({
      id:c.id, baseline:exactLabelBaseline(c.text), ai:E.detectSkills(c.text,D.SKILLS)
    }));
    const questions=cases.question_cases.map(c=>({
      id:c.id, baseline:keywordBaseline(c.question),
      ai:E.searchKnowledge(c.question,D.KNOWLEDGE)?.item.title ?? null
    }));
    const roadmaps=cases.roadmap_cases.map(c=>{
      const role=D.ROLES.find(r=>r.title===c.role);
      if(!role)throw Error('Unknown role: '+c.role);
      const missing=role.skills.filter(id=>!c.owned.includes(id));
      const base=E.alphabeticalRoadmap(missing,c.owned,D.SKILLS,3);
      const ai=E.learningRoadmap(missing,c.owned,D.SKILLS,3);
      return {label:c.label,role:role.title,owned:c.owned,missing,
        baselineHours:base.hours,aiHours:ai.hours,
        baselineSteps:base.steps.map(x=>x.id),aiSteps:ai.steps.map(x=>x.id),
        goal:ai.goal,error:ai.error||null};
    });
    process.stdout.write(JSON.stringify({nodeVersion:process.version,skill,questions,roadmaps}));
  } catch(err){console.error(err.stack||err);process.exitCode=1;}
});
