    # ===== NEW FEATURE 5: Security Research Paper Monitor =====
    def monitor_security_research(self, sources: List[str] = None) -> int:
        """
        Monitor security research papers from multiple sources.
        
        Sources:
        - arXiv.org (cs.CR - Cryptography and Security)
        - Black Hat publications
        - DEF CON papers
        - Academic security journals
        
        Extracts:
        - New vulnerability discovery techniques
        - Novel attack vectors
        - Defensive improvements
        
        Returns count of new papers added.
        """
        if sources is None:
            sources = ['arxiv', 'blackhat', 'defcon']
        
        self.logger.info(f"Monitoring security research from: {sources}")
        
        new_papers = 0
        
        for source in sources:
            if source == 'arxiv':
                new_papers += self._monitor_arxiv()
            elif source == 'blackhat':
                new_papers += self._monitor_blackhat()
            elif source == 'defcon':
                new_papers += self._monitor_defcon()
        
        self._log_update("security_research", new_papers)
        
        return new_papers


    def _monitor_arxiv(self) -> int:
        """Monitor arXiv.org for security papers."""
        self.logger.info("Checking arXiv cs.CR papers...")
        
        new_papers = 0
        
        try:
            # In production: Query arXiv API
            # url = "https://export.arxiv.org/api/query"
            # params = {
            #     'search_query': 'cat:cs.CR',
            #     'sortBy': 'lastUpdatedDate',
            #     'sortOrder': 'descending',
            #     'max_results': 50
            # }
            
            # Simulated papers
            papers = [
                {
                    'id': 'arxiv:2024.12345',
                    'title': 'Novel Techniques for Automated Vulnerability Discovery in LLM Applications',
                    'authors': ['Smith, J.', 'Doe, A.', 'Lee, K.'],
                    'published': '2024-01-15',
                    'summary': '''
                    We present a novel framework for automated vulnerability discovery in Large Language Model
                    applications. Our approach combines static analysis with dynamic testing to identify
                    prompt injection vulnerabilities, data leakage, and authentication bypasses specific to
                    LLM-integrated systems. We demonstrate our techniques on 50 real-world applications and
                    discover 127 previously unknown vulnerabilities.
                    ''',
                    'categories': ['cs.CR', 'cs.AI'],
                    'url': 'https://arxiv.org/abs/2024.12345'
                },
                {
                    'id': 'arxiv:2024.54321',
                    'title': 'Exploiting Temporal Logic Vulnerabilities in Smart Contracts',
                    'authors': ['Wang, L.', 'Garcia, M.'],
                    'published': '2024-01-10',
                    'summary': '''
                    This paper introduces a new class of vulnerabilities in smart contracts based on temporal
                    logic flaws. We show how attackers can exploit race conditions and time-dependent state
                    changes to manipulate contract behavior.
                    ''',
                    'categories': ['cs.CR'],
                    'url': 'https://arxiv.org/abs/2024.54321'
                }
            ]
            
            for paper_data in papers:
                # Extract techniques from abstract
                techniques = self._extract_techniques_from_paper(paper_data)
                
                paper = SecurityResearchPaper(
                    paper_id=paper_data['id'],
                    title=paper_data['title'],
                    authors=paper_data['authors'],
                    source='arXiv',
                    url=paper_data['url'],
                    publication_date=paper_data['published'],
                    keywords=paper_data['categories'],
                    abstract=paper_data['summary'],
                    learned_techniques=techniques
                )
                
                # Store in cache for reference
                self._store_research_paper(paper)
                
                # Learn from techniques
                for technique in techniques:
                    self._learn_technique_from_research(technique, paper.paper_id)
                
                new_papers += 1
                self.logger.info(f"Added paper: {paper.title[:50]}...")
            
        except Exception as e:
            self.logger.error(f"Error monitoring arXiv: {e}")
        
        return new_papers


    def _monitor_blackhat(self) -> int:
        """Monitor Black Hat conference papers."""
        # Simulated - in production, scrape Black Hat website
        self.logger.info("Checking Black Hat publications...")
        return 0


    def _monitor_defcon(self) -> int:
        """Monitor DEF CON conference papers."""
        # Simulated - in production, scrape DEF CON website
        self.logger.info("Checking DEF CON publications...")
        return 0


    def _extract_techniques_from_paper(self, paper: Dict) -> List[str]:
        """Extract security techniques from paper abstract."""
        summary = paper['summary'].lower()
        
        # Simple keyword extraction
        technique_keywords = {
            'static analysis': ['static analysis', 'code analysis', 'ast'],
            'dynamic testing': ['dynamic testing', 'fuzzing', 'runtime'],
            'prompt injection': ['prompt injection', 'llm injection'],
            'race conditions': ['race condition', 'time-of-check'],
            'authentication bypass': ['authentication bypass', 'auth bypass'],
            'automated discovery': ['automated discovery', 'auto-detection']
        }
        
        found_techniques = []
        for technique, keywords in technique_keywords.items():
            if any(kw in summary for kw in keywords):
                found_techniques.append(technique)
        
        return found_techniques


    def _store_research_paper(self, paper: SecurityResearchPaper):
        """Store research paper metadata."""
        paper_data = {
            'paper_id': paper.paper_id,
            'title': paper.title,
            'authors': paper.authors,
            'source': paper.source,
            'url': paper.url,
            'publication_date': paper.publication_date,
            'keywords': paper.keywords,
            'abstract': paper.abstract,
            'learned_techniques': paper.learned_techniques,
            'added_at': datetime.now(timezone.utc).isoformat()
        }
        
        cache_file = self.data_cache_dir / "research_papers.jsonl"
        with open(cache_file, "a") as f:
            f.write(json.dumps(paper_data) + "\n")


    def _learn_technique_from_research(self, technique: str, source: str):
        """Incorporate technique from research into knowledge base."""
        self.logger.info(f"Learning technique '{technique}' from {source}")
        
        # Add to techniques database
        technique_data = {
            'technique': technique,
            'source': source,
            'learned_at': datetime.now(timezone.utc).isoformat(),
            'applications': []  # To be populated as technique is used
        }
        
        cache_file = self.data_cache_dir / "learned_techniques.jsonl"
        with open(cache_file, "a") as f:
            f.write(json.dumps(technique_data) + "\n")


    # ===== NEW FEATURE 6: Bug Bounty Program Rule Monitor =====
    def monitor_program_rules(self, program_url: str, program_name: str = None) -> Dict:
        """
        Auto-detect when bug bounty programs update their rules.
        
        Scrapes program pages weekly and detects changes to:
        - Scope (new targets added/removed)
        - Prohibited actions
        - Bounty amounts
        - Ineligible vulnerabilities
        
        Args:
            program_url: URL to program page
            program_name: Name of program (for tracking)
        
        Returns dict with change detection results.
        """
        if program_name is None:
            program_name = program_url.split('//')[-1].split('/')[0]
        
        self.logger.info(f"Monitoring program rules for: {program_name}")
        
        try:
            # Fetch current program page
            current_content = self._fetch_program_page(program_url)
            
            # Extract key sections
            current_scope = self._extract_section(current_content, 'scope')
            current_out_of_scope = self._extract_section(current_content, 'out-of-scope')
            current_bounty_table = self._extract_section(current_content, 'rewards')
            current_safe_harbor = self._extract_section(current_content, 'safe harbor')
            
            # Compute hashes
            current_snapshot = ProgramRuleSnapshot(
                program_name=program_name,
                snapshot_date=datetime.now(timezone.utc).isoformat(),
                scope_hash=hashlib.sha256(current_scope.encode()).hexdigest(),
                out_of_scope_hash=hashlib.sha256(current_out_of_scope.encode()).hexdigest(),
                bounty_table_hash=hashlib.sha256(current_bounty_table.encode()).hexdigest(),
                safe_harbor_hash=hashlib.sha256(current_safe_harbor.encode()).hexdigest(),
                full_content_hash=hashlib.sha256(current_content.encode()).hexdigest()
            )
            
            # Load previous snapshot
            previous_snapshot = self._load_previous_snapshot(program_name)
            
            changes_detected = {
                'program': program_name,
                'checked_at': current_snapshot.snapshot_date,
                'changes': []
            }
            
            if previous_snapshot:
                # Compare snapshots
                if current_snapshot.scope_hash != previous_snapshot.scope_hash:
                    changes_detected['changes'].append('scope_changed')
                    self.logger.warning(f"{program_name}: SCOPE CHANGED")
                
                if current_snapshot.out_of_scope_hash != previous_snapshot.out_of_scope_hash:
                    changes_detected['changes'].append('out_of_scope_changed')
                    self.logger.warning(f"{program_name}: OUT-OF-SCOPE RULES CHANGED")
                
                if current_snapshot.bounty_table_hash != previous_snapshot.bounty_table_hash:
                    changes_detected['changes'].append('bounty_amounts_changed')
                    self.logger.warning(f"{program_name}: BOUNTY AMOUNTS CHANGED")
                
                if current_snapshot.safe_harbor_hash != previous_snapshot.safe_harbor_hash:
                    changes_detected['changes'].append('safe_harbor_changed')
                    self.logger.warning(f"{program_name}: SAFE HARBOR RULES CHANGED")
            else:
                self.logger.info(f"{program_name}: First snapshot created")
                changes_detected['changes'].append('initial_snapshot')
            
            # Save current snapshot
            self._save_program_snapshot(current_snapshot, current_content)
            
            # Update compliance rules if changes detected
            if len(changes_detected['changes']) > 0 and 'initial_snapshot' not in changes_detected['changes']:
                self._update_compliance_rules(program_name, changes_detected['changes'])
            
            return changes_detected
            
        except Exception as e:
            self.logger.error(f"Error monitoring program rules: {e}")
            return {'program': program_name, 'error': str(e)}


    def _fetch_program_page(self, url: str) -> str:
        """Fetch bug bounty program page content."""
        # In production: Use requests with appropriate headers
        # response = requests.get(url, headers={'User-Agent': 'GlasseyeOS/2.0'})
        # return response.text
        
        # Simulated content
        return f"""
        Bug Bounty Program: {url}
        
        ## Scope
        - *.example.com
        - api.example.com
        - mobile apps (iOS, Android)
        
        ## Out of Scope
        - marketing.example.com
        - *.cdn.example.com
        - Social engineering
        - Denial of service
        
        ## Rewards
        - Critical: $5,000 - $15,000
        - High: $2,500 - $5,000
        - Medium: $500 - $2,500
        - Low: $100 - $500
        
        ## Safe Harbor
        - Do not access other users' data
        - Stop testing if PII discovered
        - Report findings within 24 hours
        """


    def _extract_section(self, content: str, section_name: str) -> str:
        """Extract specific section from program page."""
        # Simple section extraction
        section_map = {
            'scope': r'##\s*Scope(.*?)##',
            'out-of-scope': r'##\s*Out of Scope(.*?)##',
            'rewards': r'##\s*Rewards(.*?)##',
            'safe harbor': r'##\s*Safe Harbor(.*?)$'
        }
        
        pattern = section_map.get(section_name, f'#.*{section_name}(.*?)#')
        match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
        
        if match:
            return match.group(1).strip()
        
        return ""


    def _load_previous_snapshot(self, program_name: str) -> Optional[ProgramRuleSnapshot]:
        """Load previous program snapshot."""
        snapshot_file = self.program_snapshots_dir / f"{program_name.replace('/', '_')}_latest.json"
        
        if not snapshot_file.exists():
            return None
        
        try:
            with open(snapshot_file, 'r') as f:
                data = json.load(f)
                return ProgramRuleSnapshot(**data)
        except Exception as e:
            self.logger.error(f"Error loading snapshot: {e}")
            return None


    def _save_program_snapshot(self, snapshot: ProgramRuleSnapshot, full_content: str):
        """Save program snapshot."""
        program_file = snapshot.program_name.replace('/', '_')
        
        # Save snapshot metadata
        snapshot_file = self.program_snapshots_dir / f"{program_file}_latest.json"
        with open(snapshot_file, 'w') as f:
            json.dump({
                'program_name': snapshot.program_name,
                'snapshot_date': snapshot.snapshot_date,
                'scope_hash': snapshot.scope_hash,
                'out_of_scope_hash': snapshot.out_of_scope_hash,
                'bounty_table_hash': snapshot.bounty_table_hash,
                'safe_harbor_hash': snapshot.safe_harbor_hash,
                'full_content_hash': snapshot.full_content_hash
            }, f, indent=2)
        
        # Archive full content with timestamp
        archive_file = self.program_snapshots_dir / f"{program_file}_{snapshot.snapshot_date.replace(':', '-')}.txt"
        with open(archive_file, 'w') as f:
            f.write(full_content)
        
        self.logger.info(f"Saved snapshot for {snapshot.program_name}")


    def _update_compliance_rules(self, program_name: str, changes: List[str]):
        """Update compliance rules when program rules change."""
        self.logger.warning(f"Updating compliance rules for {program_name}")
        
        update_record = {
            'program': program_name,
            'changes_detected': changes,
            'updated_at': datetime.now(timezone.utc).isoformat(),
            'action': 'compliance_rules_updated'
        }
        
        # Log to compliance updates
        compliance_log = Path("logs/compliance_updates.jsonl")
        with open(compliance_log, "a") as f:
            f.write(json.dumps(update_record) + "\n")
        
        # In production: Update glasseye_compliance.py rules
        # self.glasseye_compliance.reload_program_rules(program_name)


    # ===== NEW FEATURE 7: Automated Tool Update =====
    def update_generated_tools(self, force_regenerate: bool = False) -> int:
        """
        Update generated tools when new techniques discovered.
        
        Process:
        1. Identify tools that could benefit from new patterns
        2. Regenerate tools with enhanced capabilities
        3. Run tests on updated tools
        4. Replace old versions (with backup)
        
        Args:
            force_regenerate: Regenerate all tools regardless of changes
        
        Returns count of tools updated.
        """
        self.logger.info("Checking for tool updates...")
        
        tools_updated = 0
        
        try:
            # Get newly learned patterns
            new_patterns = self._get_recent_patterns(hours=24)
            
            if not new_patterns and not force_regenerate:
                self.logger.info("No new patterns to incorporate")
                return 0
            
            self.logger.info(f"Found {len(new_patterns)} new patterns to incorporate")
            
            # Get all generated tools from knowledge base
            existing_tools = self._get_existing_tools()
            
            for tool in existing_tools:
                # Check if tool should be updated
                if force_regenerate or self._should_update_tool(tool, new_patterns):
                    self.logger.info(f"Updating tool: {tool['tool_id']}")
                    
                    # Backup old version
                    self._backup_tool(tool)
                    
                    # Regenerate tool with new patterns
                    updated_tool = self._regenerate_tool(tool, new_patterns)
                    
                    # Run tests
                    tests_passed = self._test_generated_tool(updated_tool)
                    
                    if tests_passed:
                        # Replace old version
                        self._replace_tool(tool['tool_id'], updated_tool)
                        tools_updated += 1
                        self.logger.info(f"Successfully updated {tool['tool_id']}")
                    else:
                        self.logger.warning(f"Tests failed for {tool['tool_id']} - keeping old version")
            
            self._log_update("tool_updates", tools_updated)
            
        except Exception as e:
            self.logger.error(f"Error updating tools: {e}")
        
        return tools_updated


    def _get_recent_patterns(self, hours: int = 24) -> List[Dict]:
        """Get attack patterns learned in recent time window."""
        patterns = []
        cache_file = self.data_cache_dir / "attack_patterns.jsonl"
        
        if not cache_file.exists():
            return patterns
        
        cutoff_time = datetime.now(timezone.utc) - timedelta(hours=hours)
        
        with open(cache_file, 'r') as f:
            for line in f:
                pattern = json.loads(line)
                learned_at = datetime.fromisoformat(pattern['learned_at'])
                if learned_at >= cutoff_time:
                    patterns.append(pattern)
        
        return patterns


    def _get_existing_tools(self) -> List[Dict]:
        """Get list of existing generated tools."""
        # Query knowledge base for tools
        # In production: self.kb.query_tools()
        
        # For demo, return simulated tools
        return [
            {
                'tool_id': 'fuzzer_jwt_001',
                'tool_type': 'fuzzer',
                'target_vulnerability': 'JWT Authentication Bypass',
                'version': '1.0'
            },
            {
                'tool_id': 'scanner_idor_001',
                'tool_type': 'scanner',
                'target_vulnerability': 'IDOR',
                'version': '1.0'
            }
        ]


    def _should_update_tool(self, tool: Dict, new_patterns: List[Dict]) -> bool:
        """Determine if tool should be updated based on new patterns."""
        tool_vuln_type = tool['target_vulnerability'].lower()
        
        for pattern in new_patterns:
            pattern_type = pattern['type'].lower()
            # Check if pattern is relevant to this tool
            if pattern_type in tool_vuln_type or tool_vuln_type in pattern_type:
                return True
        
        return False


    def _backup_tool(self, tool: Dict):
        """Backup tool before updating."""
        backup_dir = Path("tools/backups")
        backup_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"{tool['tool_id']}_v{tool['version']}_{timestamp}.bak"
        
        # In production: Copy actual tool file
        self.logger.info(f"Backed up {tool['tool_id']} to {backup_file}")


    def _regenerate_tool(self, tool: Dict, new_patterns: List[Dict]) -> Dict:
        """Regenerate tool incorporating new patterns."""
        # In production: Use AI to regenerate tool code
        # incorporating new attack patterns
        
        updated_tool = tool.copy()
        updated_tool['version'] = f"{float(tool['version']) + 0.1:.1f}"
        updated_tool['updated_at'] = datetime.now(timezone.utc).isoformat()
        updated_tool['incorporated_patterns'] = [p['type'] for p in new_patterns]
        
        self.logger.info(f"Regenerated {tool['tool_id']} to version {updated_tool['version']}")
        
        return updated_tool


    def _test_generated_tool(self, tool: Dict) -> bool:
        """Run tests on generated tool."""
        # In production: Execute tool test suite
        # return subprocess.run(['pytest', f'tests/test_{tool["tool_id"]}.py']).returncode == 0
        
        self.logger.info(f"Testing {tool['tool_id']}...")
        return True  # Simulated pass


    def _replace_tool(self, tool_id: str, updated_tool: Dict):
        """Replace old tool version with updated version."""
        # In production: Write new tool file, update KB
        self.logger.info(f"Replaced {tool_id} with updated version")


    def _classify_vuln_type(self, text: str) -> str:
        """Classify vulnerability type from text."""
        text_lower = text.lower()
        
        if 'command' in text_lower and 'injection' in text_lower:
            return 'Command Injection'
        elif 'sql' in text_lower:
            return 'SQL Injection'
        elif 'xss' in text_lower or 'cross-site scripting' in text_lower:
            return 'XSS'
        elif 'csrf' in text_lower:
            return 'CSRF'
        elif 'idor' in text_lower:
            return 'IDOR'
        elif 'auth' in text_lower:
            return 'Authentication Bypass'
        else:
            return 'Unknown'


    # ===== Enhanced Daily/Weekly Update Methods =====
    def fetch_all_sources(self) -> Dict:
        """
        Fetch from all configured data sources.
        Respects rate limits and update frequency.
        
        Returns summary of all fetches.
        """
        self.logger.info("Fetching from all data sources...")
        
        summary = {
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'sources': {}
        }
        
        for source_name, source in self.update_sources.items():
            if not source.enabled:
                continue
            
            if not self._should_update(source):
                summary['sources'][source_name] = 'skipped (not due)'
                continue
            
            try:
                # Rate limiting
                self._respect_rate_limit(source)
                
                # Fetch based on source type
                if source_name == 'nvd_cve':
                    count = self.update_cve_database()
                elif source_name == 'github_advisories':
                    count = self.monitor_github_advisories()
                elif source_name == 'hackerone_disclosed':
                    count = self.learn_from_hackerone_disclosed()
                elif source_name == 'arxiv_security':
                    count = self._monitor_arxiv()
                else:
                    count = 0
                
                summary['sources'][source_name] = f'{count} items fetched'
                
            except Exception as e:
                summary['sources'][source_name] = f'error: {str(e)}'
                self.logger.error(f"Error fetching {source_name}: {e}")
        
        return summary


    def _respect_rate_limit(self, source: UpdateSource):
        """Implement rate limiting for API calls."""
        # In production: Track API calls and sleep if needed
        # For now, just add small delay
        time.sleep(1)


