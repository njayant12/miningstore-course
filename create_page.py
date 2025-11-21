page_content = '''export default function Home() {
  return (
    <main className="min-h-screen bg-ms-black">
      {/* Navigation */}
      <nav className="fixed top-0 left-0 right-0 z-50 bg-ms-black/90 backdrop-blur-sm border-b border-ms-gray-700">
        <div className="max-w-4xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="text-xl font-semibold text-ms-white font-[family-name:var(--font-display)] tracking-wider">
            MININGSTORE
          </div>
          <a href="mailto:jordan.german@miningstore.com" className="text-sm text-ms-gray-400 hover:text-ms-cyan transition-colors">
            Contact Jordan
          </a>
        </div>
      </nav>

      {/* Hero */}
      <section className="pt-32 pb-16 bg-gradient-to-b from-ms-purple-dark to-ms-black">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <span className="inline-block px-4 py-1.5 bg-ms-cyan/10 text-ms-cyan text-sm font-medium rounded-full mb-6 border border-ms-cyan/30">
            5-Day Email Course
          </span>
          <h1 className="text-3xl md:text-4xl lg:text-5xl font-bold text-ms-white leading-tight mb-6">
            Bitcoin Mining &amp; Energy:<br />
            <span className="text-ms-cyan">The Investment You&apos;ve Never Heard Of</span>
          </h1>
          <p className="text-xl text-ms-gray-300 max-w-2xl mx-auto">
            Why Bitcoin mining is becoming critical energy infrastructure—and how you can participate
          </p>
        </div>
      </section>

      {/* Course Objectives */}
      <section className="py-16 bg-ms-dark-gray border-b border-ms-gray-700">
        <div className="max-w-4xl mx-auto px-6">
          <h2 className="text-2xl font-semibold text-ms-white mb-8">What You&apos;ll Learn</h2>

          <div className="grid md:grid-cols-2 gap-8">
            <div>
              <ul className="space-y-3 text-ms-gray-300">
                <li className="flex items-start gap-3">
                  <span className="text-ms-cyan mt-1">1.</span>
                  <span>Why your money loses 3-7% annually (the inflation problem)</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-ms-cyan mt-1">2.</span>
                  <span>How Bitcoin works as digital gold and store of value</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-ms-cyan mt-1">3.</span>
                  <span>What Bitcoin mining actually is (not pickaxes—math and electricity)</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-ms-cyan mt-1">4.</span>
                  <span>How the energy grid works and its $100B+ problem</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-ms-cyan mt-1">5.</span>
                  <span>Why Bitcoin mining is becoming critical grid infrastructure</span>
                </li>
              </ul>
            </div>

            <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-gray-700">
              <h3 className="font-semibold text-ms-white mb-4">By the end of this series:</h3>
              <ul className="space-y-2 text-ms-gray-300 text-sm">
                <li className="flex items-start gap-2">
                  <svg className="w-4 h-4 text-ms-cyan mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                  <span>Understand why Bitcoin is an inflation hedge</span>
                </li>
                <li className="flex items-start gap-2">
                  <svg className="w-4 h-4 text-ms-cyan mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                  <span>Know how mining secures the network and generates Bitcoin</span>
                </li>
                <li className="flex items-start gap-2">
                  <svg className="w-4 h-4 text-ms-cyan mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                  <span>See why energy companies are building mining facilities</span>
                </li>
                <li className="flex items-start gap-2">
                  <svg className="w-4 h-4 text-ms-cyan mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                  <span>Evaluate your options for getting exposure</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* Day Navigation */}
      <section className="py-6 bg-ms-black border-b border-ms-gray-700 sticky top-[73px] z-40">
        <div className="max-w-4xl mx-auto px-6">
          <div className="flex flex-wrap gap-2 justify-center">
            <a href="#day1" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Day 1</a>
            <a href="#day2" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Day 2</a>
            <a href="#day3" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Day 3</a>
            <a href="#day4" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Day 4</a>
            <a href="#day5" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Day 5</a>
            <a href="#day6" className="px-4 py-2 bg-ms-dark-gray rounded-lg text-sm font-medium text-ms-gray-400 hover:bg-ms-cyan hover:text-ms-black transition-colors border border-ms-gray-700">Bonus</a>
          </div>
        </div>
      </section>

      {/* Email Content */}
      <div className="py-16">
        <div className="max-w-4xl mx-auto px-6 space-y-16">

          {/* DAY 1 */}
          <article id="day1" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-cyan to-ms-purple rounded-xl flex items-center justify-center text-ms-black font-semibold">
                1
              </span>
              <div>
                <p className="text-sm text-ms-gray-400 font-medium">Day 1</p>
                <h2 className="text-2xl font-semibold text-ms-white">The Hidden Tax Eating Your Savings</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;Why your money buys 25% less than 4 years ago (and what the smart money is doing about it)&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Opening Hook:</h3>
                  <p className="text-lg text-ms-cyan">Your dollars are melting. Not conspiracy—math.</p>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-gray-700">
                  <h3 className="font-semibold text-ms-white mb-4">The Inflation Reality</h3>
                  <p className="mb-4">Since 2020, the U.S. dollar has lost over 25% of its purchasing power. Your savings account paying 0.5% isn&apos;t keeping up—it&apos;s losing 3-7% annually in real terms.</p>
                  <ul className="space-y-3 text-sm">
                    <li><strong className="text-ms-white">$100,000 in 2020:</strong> Now buys what $75,000 did</li>
                    <li><strong className="text-ms-white">$100,000 in 2014:</strong> Now buys what $60,000 did</li>
                    <li><strong className="text-ms-white">$100,000 in 2000:</strong> Now buys what $45,000 did</li>
                  </ul>
                  <p className="mt-4 text-ms-cyan font-medium">Holding cash is a guaranteed loss. The only question is how much.</p>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">What &quot;Store of Value&quot; Actually Means</h3>
                  <p className="mb-4">A store of value is an asset that maintains purchasing power over time. For 5,000 years, gold filled this role because:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• You can&apos;t print more of it</li>
                    <li>• It&apos;s scarce and requires effort to extract</li>
                    <li>• It&apos;s durable and divisible</li>
                  </ul>
                  <p className="mt-4">But gold has limitations: it&apos;s heavy, hard to verify, expensive to store, and impossible to send digitally.</p>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Enter Bitcoin: Digital Scarcity</h3>
                  <p className="mb-4">Bitcoin was created in 2009 as the first digitally scarce asset. Its key properties:</p>
                  <ul className="space-y-2 text-sm">
                    <li><strong className="text-ms-white">Fixed supply:</strong> Only 21 million will ever exist (currently ~19.5M mined)</li>
                    <li><strong className="text-ms-white">Verifiable:</strong> Anyone can audit the supply in seconds</li>
                    <li><strong className="text-ms-white">Portable:</strong> Send $1B anywhere in 10 minutes for $1</li>
                    <li><strong className="text-ms-white">Divisible:</strong> 1 Bitcoin = 100,000,000 satoshis</li>
                  </ul>
                </div>

                <div className="bg-ms-purple/20 border border-ms-purple/40 rounded-xl p-6">
                  <h3 className="font-semibold text-ms-white mb-3">What the Institutions Are Doing</h3>
                  <p className="mb-4 text-sm">The &quot;smart money&quot; isn&apos;t waiting:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">BlackRock:</strong> Launched Bitcoin ETF (IBIT) - $20B+ in assets</li>
                    <li>• <strong className="text-ms-white">Fidelity:</strong> Offering Bitcoin in 401(k)s</li>
                    <li>• <strong className="text-ms-white">MicroStrategy:</strong> $15B+ corporate treasury in Bitcoin</li>
                    <li>• <strong className="text-ms-white">El Salvador:</strong> Bitcoin as legal tender</li>
                  </ul>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-gray-700">
                  <h3 className="font-semibold text-ms-white mb-3">What&apos;s Coming Next:</h3>
                  <ul className="space-y-2 text-sm">
                    <li className="flex items-center gap-2">
                      <svg className="w-4 h-4 text-ms-cyan" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      <span><strong className="text-ms-white">Day 2:</strong> Bitcoin as Digital Gold (Why It Works)</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <svg className="w-4 h-4 text-ms-cyan" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      <span><strong className="text-ms-white">Day 3:</strong> Bitcoin Mining Demystified</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <svg className="w-4 h-4 text-ms-cyan" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      <span><strong className="text-ms-white">Day 4:</strong> The Energy Grid&apos;s Dirty Secret</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <svg className="w-4 h-4 text-ms-cyan" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      <span><strong className="text-ms-white">Day 5:</strong> The Synergy—Bitcoin Mining as Grid Infrastructure</span>
                    </li>
                  </ul>
                </div>

                <div className="bg-ms-cyan/10 border border-ms-cyan/30 rounded-xl p-4">
                  <p className="text-sm text-ms-gray-300">
                    <strong className="text-ms-white">P.S.</strong> If you&apos;re thinking &quot;I&apos;ve heard of Bitcoin but don&apos;t really get it,&quot; you&apos;re in the right place. Tomorrow we&apos;ll break down exactly why 21 million matters—and why institutions are scrambling to accumulate.
                  </p>
                </div>
              </div>
            </div>
          </article>

          {/* DAY 2 */}
          <article id="day2" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-cyan to-ms-purple rounded-xl flex items-center justify-center text-ms-black font-semibold">
                2
              </span>
              <div>
                <p className="text-sm text-ms-gray-400 font-medium">Day 2</p>
                <h2 className="text-2xl font-semibold text-ms-white">Bitcoin as Digital Gold (Why It Works)</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;21 million. That&apos;s it. That&apos;s the thesis.&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <div>
                  <h3 className="font-semibold text-ms-white mb-3">The Scarcity Mechanics</h3>
                  <p className="text-lg text-ms-cyan mb-4">Gold worked for 5,000 years because you couldn&apos;t print more of it. Bitcoin works better.</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <p className="text-sm mb-2"><strong className="text-ms-white">Bitcoin&apos;s supply schedule:</strong></p>
                    <ul className="space-y-1 text-sm">
                      <li>• 21 million maximum supply (hard-coded, cannot change)</li>
                      <li>• New supply cut in half every 4 years (&quot;halving&quot;)</li>
                      <li>• Current inflation rate: ~1.7% annually (lower than gold)</li>
                      <li>• By 2140: All Bitcoin will be mined</li>
                    </ul>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-4">Gold vs. Bitcoin: Head to Head</h3>
                  <div className="overflow-x-auto">
                    <table className="w-full text-sm">
                      <thead>
                        <tr className="border-b border-ms-gray-700">
                          <th className="text-left py-2 text-ms-white">Property</th>
                          <th className="text-center py-2 text-ms-white">Gold</th>
                          <th className="text-center py-2 text-ms-cyan">Bitcoin</th>
                        </tr>
                      </thead>
                      <tbody className="text-ms-gray-300">
                        <tr className="border-b border-ms-gray-700">
                          <td className="py-2">Verifiable Supply</td>
                          <td className="text-center">Estimated</td>
                          <td className="text-center text-ms-cyan">Exact (auditable)</td>
                        </tr>
                        <tr className="border-b border-ms-gray-700">
                          <td className="py-2">Portability</td>
                          <td className="text-center">Heavy, costly</td>
                          <td className="text-center text-ms-cyan">Instant, global</td>
                        </tr>
                        <tr className="border-b border-ms-gray-700">
                          <td className="py-2">Divisibility</td>
                          <td className="text-center">Limited</td>
                          <td className="text-center text-ms-cyan">100M units/coin</td>
                        </tr>
                        <tr className="border-b border-ms-gray-700">
                          <td className="py-2">Storage Cost</td>
                          <td className="text-center">1-2%/year</td>
                          <td className="text-center text-ms-cyan">~$0</td>
                        </tr>
                        <tr>
                          <td className="py-2">Settlement</td>
                          <td className="text-center">Days/weeks</td>
                          <td className="text-center text-ms-cyan">10 minutes</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Common Objections (Addressed)</h3>
                  <div className="space-y-4">
                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <p className="font-medium text-ms-white mb-2">&quot;It&apos;s not backed by anything&quot;</p>
                      <p className="text-sm">Neither is the dollar since 1971. Bitcoin is backed by mathematics, energy, and a global network of computers securing it 24/7.</p>
                    </div>
                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <p className="font-medium text-ms-white mb-2">&quot;It&apos;s too volatile&quot;</p>
                      <p className="text-sm">Volatility decreases as adoption increases. Gold was volatile for decades. Bitcoin is 15 years old and already less volatile than many tech stocks.</p>
                    </div>
                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <p className="font-medium text-ms-white mb-2">&quot;Governments will ban it&quot;</p>
                      <p className="text-sm">The US just approved Bitcoin ETFs. El Salvador made it legal tender. The trajectory is regulation, not prohibition.</p>
                    </div>
                  </div>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-4 border border-ms-gray-700">
                  <p className="font-semibold text-ms-white">Tomorrow:</p>
                  <p className="text-sm text-ms-gray-300">Bitcoin doesn&apos;t come from nowhere. Tomorrow—what mining actually is and why it matters.</p>
                </div>
              </div>
            </div>
          </article>

          {/* DAY 3 */}
          <article id="day3" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-cyan to-ms-purple rounded-xl flex items-center justify-center text-ms-black font-semibold">
                3
              </span>
              <div>
                <p className="text-sm text-ms-gray-400 font-medium">Day 3</p>
                <h2 className="text-2xl font-semibold text-ms-white">Bitcoin Mining Demystified</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;Bitcoin mining isn&apos;t pickaxes—it&apos;s math and electricity&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <div>
                  <h3 className="font-semibold text-ms-white mb-3">What Mining Actually Is</h3>
                  <p className="mb-4">You&apos;ve heard &quot;mining&quot; and probably pictured caves. Here&apos;s what&apos;s actually happening:</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <p className="text-sm"><strong className="text-ms-cyan">Mining = Validating transactions with computing power</strong></p>
                    <p className="text-sm mt-2">Miners compete to solve complex mathematical puzzles. The winner gets to add the next &quot;block&quot; of transactions to the blockchain and receives newly created Bitcoin as a reward.</p>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Why It Requires Energy</h3>
                  <p className="mb-4">This is the part most people misunderstand. The energy isn&apos;t &quot;wasted&quot;—it&apos;s the security model.</p>
                  <ul className="space-y-2 text-sm">
                    <li><strong className="text-ms-white">Proof of Work:</strong> To attack Bitcoin, you&apos;d need to outspend all the honest miners combined. That costs billions in electricity.</li>
                    <li><strong className="text-ms-white">No shortcuts:</strong> You can&apos;t fake the work. Every block requires real energy expenditure.</li>
                    <li><strong className="text-ms-white">Decentralized:</strong> No company or government controls it. 100,000+ miners worldwide.</li>
                  </ul>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">The Hardware: ASICs</h3>
                  <p className="mb-4">Modern mining uses specialized computers called ASICs (Application-Specific Integrated Circuits):</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <ul className="space-y-2 text-sm">
                      <li>• <strong className="text-ms-white">Purpose-built:</strong> Only does one thing—mine Bitcoin</li>
                      <li>• <strong className="text-ms-white">Efficiency:</strong> Latest machines: 20-25 J/TH (joules per terahash)</li>
                      <li>• <strong className="text-ms-white">Cost:</strong> $2,000-$15,000 per machine</li>
                      <li>• <strong className="text-ms-white">Lifespan:</strong> 3-5 years before obsolescence</li>
                    </ul>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Who Mines Bitcoin?</h3>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">Individuals:</strong> Home miners with 1-10 machines</li>
                    <li>• <strong className="text-ms-white">Hosting facilities:</strong> Companies that manage machines for clients</li>
                    <li>• <strong className="text-ms-white">Industrial operations:</strong> Thousands of machines in warehouses</li>
                    <li>• <strong className="text-ms-white">Energy companies:</strong> Monetizing stranded/excess energy</li>
                    <li>• <strong className="text-ms-white">Nation-states:</strong> El Salvador, Russia, Iran mining at scale</li>
                  </ul>
                </div>

                <div className="bg-ms-purple/20 border border-ms-purple/40 rounded-xl p-6">
                  <h3 className="font-semibold text-ms-white mb-3">Debunking &quot;Bitcoin Wastes Energy&quot;</h3>
                  <p className="text-sm mb-4">This is the most common criticism—and the most misunderstood:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">56%+ renewable:</strong> Bitcoin mining is more renewable than any country&apos;s grid</li>
                    <li>• <strong className="text-ms-white">Uses stranded energy:</strong> Flare gas, curtailed wind/solar, remote hydro</li>
                    <li>• <strong className="text-ms-white">Grid stabilization:</strong> Miners can turn off instantly during demand spikes</li>
                    <li>• <strong className="text-ms-white">Comparison:</strong> Christmas lights in the US use more energy than Bitcoin mining globally</li>
                  </ul>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-4 border border-ms-gray-700">
                  <p className="font-semibold text-ms-white">Tomorrow:</p>
                  <p className="text-sm text-ms-gray-300">Speaking of energy—we need to talk about how the grid actually works. It&apos;s not what you think.</p>
                </div>
              </div>
            </div>
          </article>

          {/* DAY 4 */}
          <article id="day4" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-cyan to-ms-purple rounded-xl flex items-center justify-center text-ms-black font-semibold">
                4
              </span>
              <div>
                <p className="text-sm text-ms-gray-400 font-medium">Day 4</p>
                <h2 className="text-2xl font-semibold text-ms-white">The Energy Grid&apos;s Dirty Secret</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;The grid throws away enough energy to power small countries&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <div>
                  <h3 className="font-semibold text-ms-white mb-3">How the Grid Actually Works</h3>
                  <p className="text-lg text-ms-cyan mb-4">The electrical grid has a problem nobody talks about: it can&apos;t store electricity.</p>
                  <p className="mb-4">At every moment, generation must exactly equal consumption. Too much supply? The grid becomes unstable. Too little? Blackouts.</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <p className="text-sm"><strong className="text-ms-white">The fundamental challenge:</strong> Electricity is generated and consumed instantly. There&apos;s no warehouse full of electrons waiting for demand.</p>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">The Duck Curve Problem</h3>
                  <p className="mb-4">As solar adoption grows, the grid faces a shape called the &quot;duck curve&quot;:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">Midday:</strong> Solar floods the grid with power (supply spike)</li>
                    <li>• <strong className="text-ms-white">Evening:</strong> Solar disappears right when everyone gets home (demand spike)</li>
                    <li>• <strong className="text-ms-white">Result:</strong> We have too much energy at noon, not enough at 7pm</li>
                  </ul>
                  <p className="mt-4 text-ms-cyan font-medium">California regularly pays neighboring states to take excess solar power. That&apos;s not sustainable.</p>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Curtailment: Paying NOT to Produce</h3>
                  <p className="mb-4">When there&apos;s too much energy on the grid, we literally shut down renewable generation:</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <ul className="space-y-2 text-sm">
                      <li>• <strong className="text-ms-white">Texas (ERCOT):</strong> Curtailed 4.4 TWh of wind in 2023</li>
                      <li>• <strong className="text-ms-white">California:</strong> Curtailed 2.4 TWh of solar in 2023</li>
                      <li>• <strong className="text-ms-white">UK:</strong> Paid £227M to wind farms NOT to generate in 2023</li>
                    </ul>
                    <p className="mt-3 text-ms-cyan font-medium">We&apos;re paying for clean energy we can&apos;t use.</p>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Stranded Energy: Wasted Resources</h3>
                  <p className="mb-4">Beyond curtailment, vast amounts of energy go unused because there&apos;s no buyer nearby:</p>
                  <ul className="space-y-2 text-sm">
                    <li><strong className="text-ms-white">Gas flaring:</strong> Oil wells burn off natural gas because it&apos;s not worth capturing (~$20B annually wasted globally)</li>
                    <li><strong className="text-ms-white">Remote hydro:</strong> Rivers in Siberia, Iceland, Paraguay generate power no one can access</li>
                    <li><strong className="text-ms-white">Orphaned wells:</strong> Thousands of oil wells leak methane because cleanup isn&apos;t economical</li>
                  </ul>
                </div>

                <div className="bg-ms-purple/20 border border-ms-purple/40 rounded-xl p-6">
                  <h3 className="font-semibold text-ms-white mb-3">What the Grid Actually Needs</h3>
                  <p className="text-sm mb-4">The solution to all these problems is the same: <strong className="text-ms-cyan">flexible load</strong> that can:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• Turn on instantly when there&apos;s excess power</li>
                    <li>• Turn off instantly when demand spikes</li>
                    <li>• Locate anywhere (near stranded energy sources)</li>
                    <li>• Pay enough to make remote generation economical</li>
                  </ul>
                  <p className="mt-4 text-ms-cyan font-medium">Spoiler: Bitcoin mining is the only industry that fits all four criteria.</p>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-4 border border-ms-gray-700">
                  <p className="font-semibold text-ms-white">Tomorrow:</p>
                  <p className="text-sm text-ms-gray-300">How Bitcoin mining solves this $100B+ problem while generating returns for investors.</p>
                </div>
              </div>
            </div>
          </article>

          {/* DAY 5 */}
          <article id="day5" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-cyan to-ms-purple rounded-xl flex items-center justify-center text-ms-black font-semibold">
                5
              </span>
              <div>
                <p className="text-sm text-ms-gray-400 font-medium">Day 5</p>
                <h2 className="text-2xl font-semibold text-ms-white">The Synergy—Bitcoin Mining as Grid Infrastructure</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;What if the &apos;energy waste&apos; argument is exactly backwards?&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <div>
                  <h3 className="font-semibold text-ms-white mb-3">The Convergence Thesis</h3>
                  <p className="text-lg text-ms-cyan mb-4">Bitcoin mining doesn&apos;t waste energy. It might be the technology that saves renewables.</p>
                  <p>Here&apos;s the thesis: <strong className="text-ms-white">Energy is the business. Bitcoin is the monetization.</strong></p>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Bitcoin as &quot;Buyer of Last Resort&quot;</h3>
                  <p className="mb-4">Bitcoin miners will buy energy anywhere, anytime, at any scale:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">No transmission needed:</strong> Miners locate at the energy source</li>
                    <li>• <strong className="text-ms-white">Interruptible load:</strong> Turn off in seconds for demand response</li>
                    <li>• <strong className="text-ms-white">24/7 buyer:</strong> Will purchase power when no one else will</li>
                    <li>• <strong className="text-ms-white">Geographic flexibility:</strong> Remote is actually better (cheaper land, cheaper power)</li>
                  </ul>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">Real-World Case Studies</h3>
                  <div className="space-y-4">
                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <h4 className="font-semibold text-ms-white mb-2">ERCOT Texas: Grid Stabilization</h4>
                      <p className="text-sm mb-2">Texas miners participate in demand response programs:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Turn off during summer heat waves (freeing gigawatts for AC)</li>
                        <li>• Get paid by ERCOT to reduce load</li>
                        <li>• Prevented blackouts during Winter Storm Uri follow-ups</li>
                        <li className="text-ms-cyan font-medium">Result: Miners profit from volatility; grid gets stability</li>
                      </ul>
                    </div>

                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <h4 className="font-semibold text-ms-white mb-2">Flare Gas in North Dakota</h4>
                      <p className="text-sm mb-2">Oil wells flare (burn) natural gas because pipelines don&apos;t exist:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Mobile mining containers deployed at wellheads</li>
                        <li>• Convert wasted gas into Bitcoin</li>
                        <li>• Cleaner than flaring (combustion vs. incomplete burn)</li>
                        <li className="text-ms-cyan font-medium">Result: Oil companies get revenue; methane emissions drop</li>
                      </ul>
                    </div>

                    <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                      <h4 className="font-semibold text-ms-white mb-2">Paraguay Hydro</h4>
                      <p className="text-sm mb-2">Itaipu Dam generates more power than Paraguay can use:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• 90% of generation was sold to Brazil at low rates</li>
                        <li>• Now Bitcoin miners are buying the excess</li>
                        <li>• Higher revenue per kWh than Brazil was paying</li>
                        <li className="text-ms-cyan font-medium">Result: Country earns more from its natural resources</li>
                      </ul>
                    </div>
                  </div>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-3">The Economics: Why $0.045/kWh Works</h3>
                  <p className="mb-4">Mining profitability depends on electricity cost. At current Bitcoin prices:</p>
                  <div className="bg-ms-gray-800 rounded-lg p-4 border border-ms-gray-700">
                    <ul className="space-y-2 text-sm">
                      <li>• <strong className="text-ms-white">$0.02-0.04/kWh:</strong> Highly profitable (stranded energy, flare gas)</li>
                      <li>• <strong className="text-ms-white">$0.04-0.06/kWh:</strong> Profitable (industrial rates)</li>
                      <li>• <strong className="text-ms-white">$0.06-0.08/kWh:</strong> Marginal (residential rates)</li>
                      <li>• <strong className="text-ms-white">$0.08+/kWh:</strong> Generally unprofitable</li>
                    </ul>
                    <p className="mt-3 text-sm">Average U.S. residential: $0.12/kWh. That&apos;s why mining happens at industrial scale with negotiated rates.</p>
                  </div>
                </div>

                <div className="bg-ms-purple/20 border border-ms-purple/40 rounded-xl p-6">
                  <h3 className="font-semibold text-ms-white mb-3">Why Energy Companies Are Building Mining Facilities</h3>
                  <p className="text-sm mb-4">Major energy companies have realized mining is a natural fit:</p>
                  <ul className="space-y-2 text-sm">
                    <li>• <strong className="text-ms-white">Constellation Energy:</strong> Restarted Three Mile Island nuclear for AI/Bitcoin data centers</li>
                    <li>• <strong className="text-ms-white">ConocoPhillips:</strong> Piloting flare gas mining in North Dakota</li>
                    <li>• <strong className="text-ms-white">Crusoe Energy:</strong> $500M+ raised to mine on flare gas</li>
                    <li>• <strong className="text-ms-white">MARA:</strong> Partnering with utilities for demand response</li>
                  </ul>
                </div>

                <div className="bg-ms-gray-800 rounded-xl p-4 border border-ms-gray-700">
                  <p className="font-semibold text-ms-white">Bonus Day:</p>
                  <p className="text-sm text-ms-gray-300">Now you understand the thesis. Tomorrow—how to actually invest in Bitcoin mining (3 options based on your capital and goals).</p>
                </div>
              </div>
            </div>
          </article>

          {/* DAY 6 (Bonus) */}
          <article id="day6" className="scroll-mt-40">
            <div className="flex items-center gap-3 mb-6">
              <span className="flex-shrink-0 w-12 h-12 bg-gradient-to-br from-ms-magenta to-ms-purple rounded-xl flex items-center justify-center text-ms-white font-semibold text-sm">
                ★
              </span>
              <div>
                <p className="text-sm text-ms-magenta font-medium">Bonus Day</p>
                <h2 className="text-2xl font-semibold text-ms-white">How to Actually Invest in Bitcoin Mining</h2>
              </div>
            </div>

            <div className="bg-ms-dark-gray rounded-xl border border-ms-gray-700 overflow-hidden">
              <div className="bg-ms-gray-800 px-6 py-4 border-b border-ms-gray-700">
                <p className="text-sm text-ms-gray-400">Subject Line:</p>
                <p className="font-semibold text-ms-white">&quot;3 ways to get exposure (and which one makes sense for you)&quot;</p>
              </div>

              <div className="p-6 space-y-6 text-ms-gray-300 leading-relaxed">
                <p className="text-lg">Now you understand the thesis. Here are your options for getting exposure:</p>

                {/* Option 1 */}
                <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-gray-700">
                  <h3 className="font-semibold text-ms-white mb-4">Option 1: Buy Bitcoin Directly</h3>
                  <p className="text-sm mb-4">The simplest approach—just hold the asset.</p>
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <p className="text-sm font-medium text-ms-cyan mb-2">Pros:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Easiest to execute (Coinbase, Cash App, ETFs)</li>
                        <li>• Most liquid</li>
                        <li>• No operational complexity</li>
                        <li>• Lowest minimum ($10)</li>
                      </ul>
                    </div>
                    <div>
                      <p className="text-sm font-medium text-ms-magenta mb-2">Cons:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• No cash flow (appreciation only)</li>
                        <li>• Pure price exposure</li>
                        <li>• No additional upside from operations</li>
                      </ul>
                    </div>
                  </div>
                  <p className="mt-4 text-xs text-ms-cyan">Best for: Anyone. Start here if you&apos;re just getting into Bitcoin.</p>
                </div>

                {/* Option 2 */}
                <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-gray-700">
                  <h3 className="font-semibold text-ms-white mb-4">Option 2: Buy Mining Stocks</h3>
                  <p className="text-sm mb-4">Public companies that mine Bitcoin (MARA, RIOT, CLSK, etc.)</p>
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <p className="text-sm font-medium text-ms-cyan mb-2">Pros:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Easy to buy in brokerage account</li>
                        <li>• Leveraged exposure to Bitcoin price</li>
                        <li>• Liquid (can sell anytime)</li>
                      </ul>
                    </div>
                    <div>
                      <p className="text-sm font-medium text-ms-magenta mb-2">Cons:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• High volatility (2-3x Bitcoin moves)</li>
                        <li>• Management/execution risk</li>
                        <li>• Stock dilution common</li>
                        <li>• You don&apos;t own the Bitcoin</li>
                      </ul>
                    </div>
                  </div>
                  <p className="mt-4 text-xs text-ms-cyan">Best for: Traders who want leveraged exposure and can stomach volatility.</p>
                </div>

                {/* Option 3 */}
                <div className="bg-ms-gray-800 rounded-xl p-6 border border-ms-purple/40">
                  <h3 className="font-semibold text-ms-white mb-4">Option 3: Own the Machines (Hosted Mining)</h3>
                  <p className="text-sm mb-4">Purchase ASIC miners and have them hosted at a professional facility.</p>
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <p className="text-sm font-medium text-ms-cyan mb-2">Pros:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Direct Bitcoin income (to your wallet)</li>
                        <li>• Own the hardware asset</li>
                        <li>• Benefit from low electricity rates ($0.045/kWh)</li>
                        <li>• Tax advantages (depreciation, energy credits)</li>
                        <li>• 100% passive after setup</li>
                      </ul>
                    </div>
                    <div>
                      <p className="text-sm font-medium text-ms-magenta mb-2">Cons:</p>
                      <ul className="space-y-1 text-xs">
                        <li>• Higher minimum ($10K-$50K+)</li>
                        <li>• Illiquid (can&apos;t sell instantly)</li>
                        <li>• Hardware depreciation</li>
                        <li>• Operational risk (uptime, facility)</li>
                      </ul>
                    </div>
                  </div>
                  <p className="mt-4 text-xs text-ms-cyan">Best for: Investors with $25K+ who want direct Bitcoin exposure and cash flow.</p>
                </div>

                <div>
                  <h3 className="font-semibold text-ms-white mb-4">What to Look for in a Hosting Provider</h3>
                  <p className="mb-4 text-sm">If you go the hosted mining route, evaluate:</p>
                  <ul className="space-y-2 text-sm">
                    <li><strong className="text-ms-white">Electricity cost:</strong> Should be $0.04-0.06/kWh all-in</li>
                    <li><strong className="text-ms-white">Uptime:</strong> 95%+ (downtime kills profitability)</li>
                    <li><strong className="text-ms-white">Transparency:</strong> Daily/weekly production reports</li>
                    <li><strong className="text-ms-white">Track record:</strong> Years in operation, machines hosted</li>
                    <li><strong className="text-ms-white">Hardware options:</strong> New-gen machines (S21, M60, etc.)</li>
                    <li><strong className="text-ms-white">Contract terms:</strong> Length, exit options, fees</li>
                  </ul>
                </div>

                <div className="bg-gradient-to-br from-ms-purple to-ms-purple-dark text-ms-white rounded-xl p-6">
                  <h3 className="font-semibold mb-3">Ready to Explore Hosted Mining?</h3>
                  <p className="text-sm text-ms-gray-200 mb-4">If you&apos;re interested in owning miners and earning Bitcoin directly:</p>
                  <p className="text-sm text-ms-gray-200 mb-4">I&apos;d be happy to discuss:</p>
                  <ul className="space-y-1 text-sm text-ms-gray-200">
                    <li>• Current machine availability and pricing</li>
                    <li>• Expected returns at current Bitcoin price/difficulty</li>
                    <li>• How to structure for tax efficiency</li>
                    <li>• Our facility operations and track record</li>
                  </ul>
                  <a href="mailto:jordan.german@miningstore.com" className="inline-block mt-4 bg-ms-cyan text-ms-black px-6 py-3 rounded-lg font-semibold text-sm hover:bg-ms-cyan-dark transition-colors">
                    Email Jordan →
                  </a>
                </div>

                <div className="bg-ms-cyan/10 border border-ms-cyan/30 rounded-xl p-4">
                  <p className="text-sm text-ms-gray-300">
                    <strong className="text-ms-white">Not ready yet?</strong> That&apos;s completely fine. The best investors are educated and patient. Take your time—and feel free to reply to any of these emails with questions.
                  </p>
                </div>
              </div>
            </div>
          </article>

        </div>
      </div>

      {/* Footer */}
      <footer className="bg-ms-dark-gray text-ms-white py-12 border-t border-ms-gray-700">
        <div className="max-w-4xl mx-auto px-6">
          <div className="mb-8">
            <h3 className="font-semibold text-lg mb-4 font-[family-name:var(--font-display)] tracking-wider">MININGSTORE</h3>
            <p className="text-ms-gray-400 text-sm mb-2">Profitable Bitcoin Mining and Management</p>
            <p className="text-ms-gray-400 text-sm">jordan.german@miningstore.com</p>
          </div>

          <div className="border-t border-ms-gray-700 pt-8">
            <p className="text-xs text-ms-gray-500 leading-relaxed mb-4">
              <strong>Disclaimer:</strong> Bitcoin mining involves significant risks including hardware obsolescence, electricity cost fluctuations, Bitcoin price volatility, and regulatory changes. Past performance is not indicative of future results. This content is for educational purposes only and should not be construed as investment advice. Always conduct your own research and consult with financial advisors before making investment decisions.
            </p>
            <p className="text-xs text-ms-gray-500">
              © {new Date().getFullYear()} MiningStore. All rights reserved.
            </p>
          </div>
        </div>
      </footer>
    </main>
  );
}
'''

with open('C:/Users/Owner/Documents/Coding/miningstore-course/src/app/page.tsx', 'w', encoding='utf-8') as f:
    f.write(page_content)

print("page.tsx created successfully")
