import { chromium } from 'playwright';
import assert from 'node:assert/strict';
const browser=await chromium.launch({headless:true});
try {
 const page=await browser.newPage();
 await page.goto('http://localhost:5173');
 await page.getByLabel('Username').fill('student_'+Date.now());
 await page.getByLabel('Password (10+ characters)').fill('synthetic-password');
 await page.getByLabel('Batch (registration only)').fill('2027');
 await page.getByRole('button',{name:'Register student'}).click();
 await page.getByRole('heading',{name:'Build your skill profile'}).waitFor();
 await page.getByRole('button',{name:'Add skill'}).click();
 await page.getByLabel('Skill',{exact:true}).fill('Java');
 await page.getByLabel('Evidence',{exact:true}).fill('Synthetic project');
 await page.getByRole('button',{name:'Save and assess'}).click();
 await page.getByRole('heading',{name:'Assessment',exact:true}).waitFor();
 await page.getByRole('button',{name:'Generate learning plan'}).first().click();
 await page.getByRole('heading',{name:'Learning plan'}).waitFor();
 await page.getByRole('button',{name:/Sign out/}).click();
 await page.getByLabel('Username').fill('hod');
 await page.getByLabel('Password (10+ characters)').fill('synthetic-admin-password');
 await page.getByRole('button',{name:'Sign in',exact:true}).click();
 await page.getByRole('heading',{name:'Department overview'}).waitFor();
 assert.ok(await page.getByText('java — 1',{exact:true}).isVisible());
 await page.getByRole('button',{name:'Benchmark editor'}).click();
 await page.getByRole('heading',{name:'Import sourced industry postings'}).waitFor();
 console.log('Browser acceptance workflow passed');
} finally {await browser.close();}
