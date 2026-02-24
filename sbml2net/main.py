'''
this is the main routine for sbml2net
'''
import logging
from sbml2net.parser import parser

def initialize_logging() -> None:
    '''Set up and configure logging.
        Arguments: None
        Returns: None'''
    logging_level = logging.DEBUG
    logging.basicConfig(
        level=logging_level,
        format='[%(asctime)s] %(levelname)-10s: %(message)s',
        datefmt='%H:%M:%S')
    logging.info("Running sbml2net version 0.0.1...")

def main():
    '''
    main routine for sbml2net
    '''
    initialize_logging()
    args = parser.parse_args()
    logging.getLogger().setLevel(args.logging)

if __name__ == "__main__":
    main()
