from pathlib import Path
SITE=Path('/root/.hermes/profiles/interlinker/work/row242_neocities_printers/site')
more='''
<p><strong>Service corridor check.</strong> Offices should plan the physical route around the printer, not only the machine specs. Someone will need to carry paper, pull out trays, remove a jammed sheet, replace toner, collect a warm stack, and sort documents without blocking a walkway. A printer that has enough breathing room is faster in practice because people can use it without awkward movements.</p>
<p><strong>Mixed-document behavior.</strong> Real office jobs are rarely one perfect stack of identical pages. A team may print a report with charts, a few labels, envelopes, a signed form, and a black-and-white draft in the same hour. The printer should handle common paper changes and driver settings clearly so the user does not waste time guessing which tray or mode is active.</p>
<p><strong>Supply warning habits.</strong> High-speed printers need honest warnings. If toner alerts appear too late, the office may run out during a deadline; if alerts appear too early, staff may ignore them. Look for clear supply status, easy cartridge access, and a routine for keeping backup supplies without overstocking expensive consumables.</p>
<p><strong>Shared accountability.</strong> A shared printer works best when responsibility is simple. Decide who restocks paper, who orders toner, who clears repeated jams, and who checks the queue before a meeting. The printer itself should support that routine with visible messages and controls that do not require specialist knowledge.</p>
<p><strong>Growth allowance.</strong> A small office can outgrow a personal printer quickly. If hiring, client volume, shipping, or compliance paperwork is increasing, choose a printer with enough capacity and durability for the next stage. Buying only for today’s lightest month can make the office replace the machine sooner than expected.</p>
'''
for fp in SITE.glob('*.html'):
 if fp.name in ['about.html','contact.html','privacy.html']: continue
 txt=fp.read_text()
 if 'Service corridor check' in txt: continue
 if fp.name=='index.html': txt=txt.replace('</section><div class="grid">',more+'</section><div class="grid">',1)
 else: txt=txt.replace('</section><div class="cta">',more+'</section><div class="cta">',1)
 fp.write_text(txt)
print('more')
